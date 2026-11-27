"""
Universal OpenAI-Compatible LLM Client.
Works seamlessly with OpenRouter, Ollama (Local), LM Studio (Local), Groq, and DeepSeek.
Includes offline MockLLM for unit testing without API keys.
"""

import json
import time
import urllib.request
import urllib.error
from typing import Dict, List, Optional, Any, Callable


class LLMClient:
    """Base class for LLM backends."""
    def __init__(self, model: str):
        self.model = model

    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        raise NotImplementedError


class UniversalLLM(LLMClient):
    """
    HTTP client for any OpenAI-compatible API endpoint.
    Zero third-party library dependencies (uses Python standard library).
    """
    def __init__(
        self,
        api_base: str,
        api_key: str = "",
        model: str = "gpt-4o-mini",
        timeout: int = 90,
        max_retries: int = 2
    ):
        super().__init__(model=model)
        self.api_base = api_base.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self.max_retries = max_retries

    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        url = f"{self.api_base}/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "BrandNexus-A2A/1.0"
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature
        }
        data_bytes = json.dumps(payload).encode("utf-8")

        last_error = None
        for attempt in range(1, self.max_retries + 2):
            req = urllib.request.Request(url, data=data_bytes, headers=headers, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    resp_json = json.loads(resp.read().decode("utf-8"))
                    choice = resp_json.get("choices", [{}])[0]
                    content = choice.get("message", {}).get("content", "")
                    return content
            except urllib.error.HTTPError as e:
                err_msg = e.read().decode("utf-8", errors="ignore")
                last_error = f"HTTP {e.code}: {err_msg}"
                if e.code in (429, 500, 502, 503, 504) and attempt <= self.max_retries:
                    time.sleep(1.5 * attempt)
                    continue
                return f"[LLM ERROR: {last_error}]"
            except Exception as e:
                last_error = str(e)
                if attempt <= self.max_retries:
                    time.sleep(1.0 * attempt)
                    continue
                return f"[NETWORK ERROR: {last_error}]"

        return f"[LLM ERROR: Max retries exceeded: {last_error}]"


class MockLLM(LLMClient):
    """
    Offline Mock LLM for CI/CD and unit testing.
    Responds deterministically based on caller role or custom mock handler.
    """
    def __init__(self, model: str = "mock-model", custom_responder: Optional[Callable[[List[Dict[str, str]]], str]] = None):
        super().__init__(model=model)
        self.custom_responder = custom_responder
        self.call_history: List[List[Dict[str, str]]] = []

    def chat(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        self.call_history.append(messages)
        if self.custom_responder:
            return self.custom_responder(messages)

        last_user_msg = messages[-1]["content"] if messages else ""
        return f"[MOCK {self.model.upper()} RESPONSE for query: '{last_user_msg[:60]}...']"

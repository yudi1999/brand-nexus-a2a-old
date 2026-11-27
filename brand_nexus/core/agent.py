"""
Base Agent Implementation for A2A Architecture.
Encapsulates system identity, conversation memory, tool execution, and message dispatch.
"""

from typing import Dict, List, Optional, Any, Callable
from brand_nexus.core.llm_client import LLMClient
from brand_nexus.core.protocol import A2AMessage, MessageIntent


class BaseAgent:
    """
    Independent autonomous agent node.
    Can receive structured A2A messages, query internal tools, and emit responses.
    """
    def __init__(
        self,
        name: str,
        role: str,
        description: str,
        system_prompt: str,
        llm: LLMClient
    ):
        self.name = name.lower().strip()
        self.role = role
        self.description = description
        self.system_prompt = system_prompt
        self.llm = llm
        self.tools: Dict[str, Callable[..., str]] = {}
        self.history: List[Dict[str, str]] = []
        self._init_memory()

    def _init_memory(self):
        self.history = [{"role": "system", "content": self.system_prompt}]

    def reset_memory(self):
        """Clears working memory while preserving base system prompt."""
        self._init_memory()

    def register_tool(self, name: str, tool_fn: Callable[..., str]):
        """Attaches a local execution tool to this agent."""
        self.tools[name] = tool_fn

    def format_prompt(self, msg: A2AMessage) -> str:
        """Formats an incoming A2A message into LLM user prompt."""
        header = f"[INCOMING A2A MESSAGE | SENDER: @{msg.sender.upper()} | INTENT: {msg.intent.value}]"
        body = f"{header}\n\n{msg.content}"
        if msg.context:
            ctx_formatted = "\n".join(f"- {k}: {v}" for k, v in msg.context.items())
            body += f"\n\n[CONTEXT / METADATA]:\n{ctx_formatted}"
        return body

    def process_message(self, msg: A2AMessage) -> A2AMessage:
        """
        Processes an incoming structured message and produces a response message.
        """
        user_prompt = self.format_prompt(msg)
        self.history.append({"role": "user", "content": user_prompt})

        raw_response = self.llm.chat(self.history)
        self.history.append({"role": "assistant", "content": raw_response})

        # Determine response intent
        res_intent = MessageIntent.RESPONSE
        if msg.intent == MessageIntent.CRITIQUE:
            res_intent = MessageIntent.CRITIQUE
        elif msg.intent == MessageIntent.TASK_DELEGATION:
            res_intent = MessageIntent.RESPONSE

        return A2AMessage(
            thread_id=msg.thread_id,
            sender=self.name,
            recipient=msg.sender,
            intent=res_intent,
            content=raw_response,
            context={"in_reply_to": msg.id, "model_used": self.llm.model}
        )

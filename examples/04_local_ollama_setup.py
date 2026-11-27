#!/usr/bin/env python3
"""
Example 04: Hybrid Cloud + Local Ollama Setup.
Demonstrates running free local offline models on your laptop GPU (RTX 3050)
alongside cloud frontier models via OpenRouter.
"""

import os
from brand_nexus.core.bus import MessageBus
from brand_nexus.core.llm_client import UniversalLLM
from brand_nexus.roles import BrandManager, AnalystAgent, CopywriterAgent
from brand_nexus.workflows import execute_delegation
from brand_nexus.utils import print_banner, print_agent_box


def main():
    print_banner()

    openrouter_key = os.getenv("OPENROUTER_API_KEY", "")
    if not openrouter_key:
        print("[!] Note: Set OPENROUTER_API_KEY environment variable to test live API calls.")
        print("[!] Example: export OPENROUTER_API_KEY='sk-or-v1-...'")
        return

    # Manager: Cloud model with high reasoning (Claude 3.5 Sonnet)
    llm_manager = UniversalLLM(
        api_base="https://openrouter.ai/api/v1",
        api_key=openrouter_key,
        model="anthropic/claude-3.5-sonnet"
    )

    # Analyst: 100% Free Local Model on Laptop via Ollama (Qwen 2.5 7B or Llama 3.2)
    # Ensure Ollama is running: `ollama run qwen2.5:7b`
    llm_local_analyst = UniversalLLM(
        api_base="http://127.0.0.1:11434/v1",
        api_key="ollama",
        model="qwen2.5:7b"
    )

    bus = MessageBus()
    bus.register_agent(BrandManager(llm=llm_manager, name="zavier"))
    bus.register_agent(AnalystAgent(llm=llm_local_analyst, name="analyst"))

    print("[*] Hybrid Dispatch: @ZAVIER (Claude 3.5 Cloud) -> @ANALYST (Qwen 2.5 Local GPU)...")
    reply = execute_delegation(
        bus=bus,
        sender="zavier",
        target_agent="analyst",
        task="Identify 3 key friction points consumers face when buying local streetwear brands in Indonesia."
    )

    print_agent_box(reply.sender, reply.recipient, reply.intent.value, reply.content)


if __name__ == "__main__":
    main()

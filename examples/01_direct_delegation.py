#!/usr/bin/env python3
"""
Example 01: Direct Manager-to-Subordinate Task Delegation.
Demonstrates Zavier delegating tagline creation to Copywriter Agent.
"""

from brand_nexus.core.bus import MessageBus
from brand_nexus.core.llm_client import MockLLM
from brand_nexus.roles import BrandManager, CopywriterAgent
from brand_nexus.workflows import execute_delegation
from brand_nexus.utils import print_banner, print_agent_box


def main():
    print_banner()

    # Initialize bus and agents with MockLLM (or replace with UniversalLLM for live calls)
    bus = MessageBus()
    bus.register_agent(BrandManager(llm=MockLLM("claude-3.5-sonnet"), name="zavier"))
    bus.register_agent(CopywriterAgent(llm=MockLLM("deepseek-chat"), name="copywriter"))

    print("[*] Delegating task from @ZAVIER to @COPYWRITER...")
    task_desc = (
        "Develop 3 brand tagline options for an artisanal cold-brew coffee brand named 'OBSIDIAN ROAST'. "
        "Tone: premium, nocturnal, intense, minimalist."
    )

    reply = execute_delegation(
        bus=bus,
        sender="zavier",
        target_agent="copywriter",
        task=task_desc
    )

    print_agent_box(reply.sender, reply.recipient, reply.intent.value, reply.content)


if __name__ == "__main__":
    main()

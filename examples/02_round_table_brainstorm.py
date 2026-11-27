#!/usr/bin/env python3
"""
Example 02: Collaborative Round-Table Brainstorming.
Demonstrates peer-to-peer discourse where each agent contributes sequentially.
"""

from brand_nexus.core.bus import MessageBus
from brand_nexus.core.llm_client import MockLLM
from brand_nexus.roles import (
    BrandManager,
    AnalystAgent,
    CopywriterAgent,
    CreativeAgent,
    ComplianceAgent
)
from brand_nexus.workflows import run_round_table
from brand_nexus.utils import print_banner, print_agent_box


def main():
    print_banner()

    bus = MessageBus()
    bus.register_agent(BrandManager(llm=MockLLM("manager-engine"), name="zavier"))
    bus.register_agent(AnalystAgent(llm=MockLLM("ollama-qwen2.5"), name="analyst"))
    bus.register_agent(CopywriterAgent(llm=MockLLM("deepseek-v3"), name="copywriter"))
    bus.register_agent(CreativeAgent(llm=MockLLM("flux-director"), name="creative"))
    bus.register_agent(ComplianceAgent(llm=MockLLM("safety-auditor"), name="compliance"))

    topic = "Launch strategy for a sustainable bamboo mechanical keyboard targeting software engineers."

    print(f"[*] Initiating Round Table on: '{topic}'")
    result = run_round_table(bus=bus, topic=topic)

    for item in result["transcript"]:
        print_agent_box(item["agent"], "zavier", "CONTRIBUTION", item["contribution"])

    print("\n[ZAVIER EXECUTIVE SUMMARY]:")
    print(result["manager_synthesis"])


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Brand Nexus A2A - CLI Entrypoint
Heterogeneous Multi-Agent Brand Management & Orchestration Framework
"""

import argparse
import json
import os
import sys

from brand_nexus.core.bus import MessageBus
from brand_nexus.core.llm_client import UniversalLLM, MockLLM
from brand_nexus.roles import (
    BrandManager,
    CopywriterAgent,
    CreativeAgent,
    AnalystAgent,
    ComplianceAgent
)
from brand_nexus.workflows import (
    execute_delegation,
    run_round_table,
    execute_campaign_pipeline
)
from brand_nexus.utils import print_banner, print_agent_box, BusAuditLogger


def load_config(config_path: str = "config.json") -> dict:
    """Loads configuration file if exists, otherwise returns defaults."""
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"[!] Warning: Failed to parse {config_path}: {e}")
    return {}


def initialize_system(use_mock: bool = False, config_path: str = "config.json") -> MessageBus:
    """Initializes the multi-agent roster and message bus."""
    bus = MessageBus()
    bus.add_listener(BusAuditLogger("a2a_audit_log.jsonl"))

    config = load_config(config_path)
    openrouter_key = os.getenv("OPENROUTER_API_KEY", config.get("openrouter_api_key", ""))
    ollama_base = os.getenv("OLLAMA_API_BASE", config.get("ollama_api_base", "http://127.0.0.1:11434/v1"))

    # Determine backend per agent
    if use_mock or (not openrouter_key and not os.path.exists("/tmp/enable_live_api")):
        # Offline mode with rich mock responders
        llm_zavier = MockLLM("mock-claude-3.5-sonnet")
        llm_analyst = MockLLM("mock-ollama-qwen2.5:7b")
        llm_copywriter = MockLLM("mock-deepseek-chat")
        llm_creative = MockLLM("mock-flux-art-director")
        llm_compliance = MockLLM("mock-safety-auditor")
    else:
        # Live multi-model configuration
        llm_zavier = UniversalLLM(
            api_base="https://openrouter.ai/api/v1",
            api_key=openrouter_key,
            model=config.get("models", {}).get("manager", "anthropic/claude-3.5-sonnet")
        )
        llm_analyst = UniversalLLM(
            api_base=ollama_base,
            api_key="ollama",
            model=config.get("models", {}).get("analyst", "qwen2.5:7b")
        )
        llm_copywriter = UniversalLLM(
            api_base="https://openrouter.ai/api/v1",
            api_key=openrouter_key,
            model=config.get("models", {}).get("copywriter", "deepseek/deepseek-chat")
        )
        llm_creative = UniversalLLM(
            api_base="https://openrouter.ai/api/v1",
            api_key=openrouter_key,
            model=config.get("models", {}).get("creative", "anthropic/claude-3.5-sonnet")
        )
        llm_compliance = UniversalLLM(
            api_base="https://openrouter.ai/api/v1",
            api_key=openrouter_key,
            model=config.get("models", {}).get("compliance", "openai/gpt-4o-mini")
        )

    # Register Agents
    bus.register_agent(BrandManager(llm=llm_zavier, name="zavier"))
    bus.register_agent(AnalystAgent(llm=llm_analyst, name="analyst"))
    bus.register_agent(CopywriterAgent(llm=llm_copywriter, name="copywriter"))
    bus.register_agent(CreativeAgent(llm=llm_creative, name="creative"))
    bus.register_agent(ComplianceAgent(llm=llm_compliance, name="compliance"))

    return bus


def main():
    parser = argparse.ArgumentParser(
        description="Brand Nexus A2A - Heterogeneous Multi-Agent Brand Orchestration"
    )
    subparsers = parser.add_subparsers(dest="command", help="Operational Subcommands")

    # Command: list
    subparsers.add_parser("list", help="List all registered agents and assigned LLM models")

    # Command: delegate
    p_del = subparsers.add_parser("delegate", help="Delegate a direct task to a specific sub-agent")
    p_del.add_argument("--to", required=True, help="Target agent name (e.g. copywriter, analyst)")
    p_del.add_argument("--task", required=True, help="Task instruction description")
    p_del.add_argument("--mock", action="store_true", help="Force mock offline execution")

    # Command: roundtable
    p_rt = subparsers.add_parser("roundtable", help="Execute multi-agent round-table brainstorm")
    p_rt.add_argument("--topic", required=True, help="Campaign brief or discussion topic")
    p_rt.add_argument("--mock", action="store_true", help="Force mock offline execution")

    # Command: campaign
    p_camp = subparsers.add_parser("campaign", help="Execute full 5-stage autonomous campaign pipeline")
    p_camp.add_argument("--brand", required=True, help="Brand or product name")
    p_camp.add_argument("--industry", default="Consumer Tech", help="Industry sector")
    p_camp.add_argument("--brief", required=True, help="Core mission, product details and value proposition")
    p_camp.add_argument("--output", default="campaign_dossier.md", help="Path to save markdown output")
    p_camp.add_argument("--mock", action="store_true", help="Force mock offline execution")

    args = parser.parse_args()

    if not args.command:
        print_banner()
        parser.print_help()
        sys.exit(0)

    use_mock = getattr(args, "mock", False)
    bus = initialize_system(use_mock=use_mock)

    if args.command == "list":
        print_banner()
        print("ACTIVE AGENT ROSTER:")
        print("=" * 70)
        for agent in bus.list_agents():
            print(f"- @{agent['name'].ljust(12)} | {agent['role'].ljust(35)} [Engine: {agent['model']}]")
            print(f"  Role Bio: {agent['description']}")
        print("=" * 70)

    elif args.command == "delegate":
        print_banner()
        print(f"[*] Delegating task to @{args.to}...")
        reply = execute_delegation(
            bus=bus,
            sender="zavier",
            target_agent=args.to,
            task=args.task
        )
        print_agent_box(reply.sender, reply.recipient, reply.intent.value, reply.content)

    elif args.command == "roundtable":
        print_banner()
        print(f"[*] Starting Round-Table Brainstorm on topic: '{args.topic}'")
        res = run_round_table(bus=bus, topic=args.topic)
        for item in res["transcript"]:
            print_agent_box(item["agent"], "zavier", "CONTRIBUTION", item["contribution"])
        print("\n" + "=" * 70)
        print("EXECUTIVE SUMMARY FROM ZAVIER:")
        print("=" * 70)
        print(res["manager_synthesis"])

    elif args.command == "campaign":
        print_banner()
        print(f"[*] Launching 5-Stage Autonomous Campaign Pipeline for '{args.brand}'...")
        pkg = execute_campaign_pipeline(
            bus=bus,
            brand_name=args.brand,
            target_industry=args.industry,
            brief=args.brief
        )
        md_text = pkg.to_markdown()
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(md_text)
        print(f"\n[✓] Campaign completed successfully!")
        print(f"[✓] Master Dossier saved to: {os.path.abspath(args.output)}")


if __name__ == "__main__":
    main()

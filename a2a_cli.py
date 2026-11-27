#!/usr/bin/env python3
"""
a2a_cli.py - Standalone CLI Tool for Agent-to-Agent Communication.
Allows AI agents to discover peers, delegate tasks, and fetch results via CLI.
"""

import sys
import json
import os

# Add repo root to sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from brand_nexus.tools.agent_tools import (
    list_subagents,
    ask_subagent,
    broadcast_to_team,
    TOOL_SCHEMAS
)


def print_help():
    print("""
Brand Nexus A2A - CLI Tool Interface for AI Agents

Usage:
  python3 a2a_cli.py list
      List all active registered sub-agents and their LLM engines.

  python3 a2a_cli.py ask <agent_name> "<instruction>" ["<context>"]
      Delegate a task to a specialized sub-agent and print the output.

  python3 a2a_cli.py broadcast "<topic>" "<message>"
      Broadcast an announcement to all sub-agents.

  python3 a2a_cli.py schema
      Print OpenAI-compatible tool call schema in JSON.
""")


def main():
    if len(sys.argv) < 2:
        print_help()
        sys.exit(1)

    cmd = sys.argv[1].lower()

    if cmd == "list":
        print(list_subagents())
    elif cmd == "schema":
        print(json.dumps(TOOL_SCHEMAS, indent=2))
    elif cmd == "ask":
        if len(sys.argv) < 4:
            print("Error: Missing arguments.")
            print("Usage: python3 a2a_cli.py ask <agent_name> \"<instruction>\" [\"<context>\"]")
            sys.exit(1)
        target = sys.argv[2]
        instruction = sys.argv[3]
        context = sys.argv[4] if len(sys.argv) > 4 else None
        result = ask_subagent(target_agent=target, instruction=instruction, context=context)
        print(result)
    elif cmd == "broadcast":
        if len(sys.argv) < 4:
            print("Error: Missing arguments.")
            print("Usage: python3 a2a_cli.py broadcast \"<topic>\" \"<message>\"")
            sys.exit(1)
        topic = sys.argv[2]
        msg = sys.argv[3]
        results = broadcast_to_team(topic=topic, message=msg)
        for agent, reply in results.items():
            print(f"=== @{agent.upper()} ===")
            print(reply)
            print("-" * 40)
    else:
        print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()

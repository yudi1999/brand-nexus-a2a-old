"""
Agent-to-Agent (A2A) Tool Interface.
Designed to be invoked by AI Agents as Function Calls or CLI commands.
Supports heterogeneous models: OpenRouter, Ollama (local RTX), Claude, DeepSeek.
"""

import json
import os
import sys
from typing import Dict, Any, List, Optional

from brand_nexus.core.bus import MessageBus
from brand_nexus.core.llm_client import UniversalLLM, MockLLM
from brand_nexus.core.protocol import A2AMessage, MessageIntent
from brand_nexus.roles import (
    BrandManager,
    CopywriterAgent,
    CreativeAgent,
    AnalystAgent,
    ComplianceAgent
)


def create_default_bus(config_path: str = "config.json") -> MessageBus:
    """Builds and wires up the default agent bus with configured models."""
    config = {}
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                config = json.load(f)
        except Exception:
            pass

    openrouter_key = os.getenv("OPENROUTER_API_KEY", config.get("openrouter_api_key", ""))
    ollama_base = os.getenv("OLLAMA_API_BASE", config.get("ollama_api_base", "http://127.0.0.1:11434/v1"))

    bus = MessageBus()

    if not openrouter_key and not os.path.exists("/tmp/enable_live_api"):
        # Safe fallback mock engine when API key is not yet set
        bus.register_agent(BrandManager(llm=MockLLM("mock-manager"), name="zavier"))
        bus.register_agent(CopywriterAgent(llm=MockLLM("mock-deepseek-chat"), name="copywriter"))
        bus.register_agent(CreativeAgent(llm=MockLLM("mock-claude-sonnet"), name="creative"))
        bus.register_agent(AnalystAgent(llm=MockLLM("mock-qwen2.5:7b"), name="analyst"))
        bus.register_agent(ComplianceAgent(llm=MockLLM("mock-safety-auditor"), name="compliance"))
    else:
        # Live multi-model configuration
        models = config.get("models", {})
        bus.register_agent(BrandManager(
            llm=UniversalLLM(
                api_base="https://openrouter.ai/api/v1",
                api_key=openrouter_key,
                model=models.get("manager", "anthropic/claude-3.5-sonnet")
            ),
            name="zavier"
        ))
        bus.register_agent(CopywriterAgent(
            llm=UniversalLLM(
                api_base="https://openrouter.ai/api/v1",
                api_key=openrouter_key,
                model=models.get("copywriter", "deepseek/deepseek-chat")
            ),
            name="copywriter"
        ))
        bus.register_agent(CreativeAgent(
            llm=UniversalLLM(
                api_base="https://openrouter.ai/api/v1",
                api_key=openrouter_key,
                model=models.get("creative", "anthropic/claude-3.5-sonnet")
            ),
            name="creative"
        ))
        bus.register_agent(AnalystAgent(
            llm=UniversalLLM(
                api_base=ollama_base,
                api_key="ollama",
                model=models.get("analyst", "qwen2.5:7b")
            ),
            name="analyst"
        ))
        bus.register_agent(ComplianceAgent(
            llm=UniversalLLM(
                api_base="https://openrouter.ai/api/v1",
                api_key=openrouter_key,
                model=models.get("compliance", "openai/gpt-4o-mini")
            ),
            name="compliance"
        ))

    return bus


# Global cached bus instance
_DEFAULT_BUS: Optional[MessageBus] = None


def get_bus() -> MessageBus:
    global _DEFAULT_BUS
    if _DEFAULT_BUS is None:
        _DEFAULT_BUS = create_default_bus()
    return _DEFAULT_BUS


# ============================================================
# Callable Tools for AI Agents
# ============================================================

def list_subagents() -> str:
    """Returns a list of all active sub-agents, their roles, and models."""
    bus = get_bus()
    agents = bus.list_agents()
    lines = ["Active Sub-Agents Roster:"]
    for a in agents:
        lines.append(f"- @{a['name']}: {a['role']} ({a['description']}) [Model: {a['model']}]")
    return "\n".join(lines)


def ask_subagent(
    target_agent: str,
    instruction: str,
    context: Optional[str] = None,
    sender: str = "zavier"
) -> str:
    """
    Sends a task instruction to a specific sub-agent and returns their response.
    
    Args:
        target_agent: The name of the recipient agent (e.g., 'copywriter', 'creative', 'analyst', 'compliance').
        instruction: The task prompt or question.
        context: Optional brief or background info.
        sender: The sender agent name (default: 'zavier').
    """
    bus = get_bus()
    target = target_agent.lower().strip("@")
    
    # Check if agent exists
    available = [a["name"] for a in bus.list_agents()]
    if target not in available:
        return f"Error: Agent '@{target_agent}' is not registered. Available agents: {', '.join(available)}"

    msg = A2AMessage(
        sender=sender,
        recipient=target,
        intent=MessageIntent.TASK_DELEGATION,
        content=instruction,
        context={"extra_context": context} if context else {}
    )

    try:
        reply = bus.dispatch(msg)
        return reply.content
    except Exception as e:
        return f"[Tool Error]: Gagal berkomunikasi dengan agent @{target}: {str(e)}"


def broadcast_to_team(topic: str, message: str, sender: str = "zavier") -> Dict[str, str]:
    """Broadcasts an announcement or brief to all agents in the bus."""
    bus = get_bus()
    msg = A2AMessage(
        sender=sender,
        recipient="all",
        intent=MessageIntent.BROADCAST,
        content=f"TOPIC: {topic}\n\n{message}"
    )
    responses = bus.broadcast(msg)
    return {r.sender: r.content for r in responses}


# ============================================================
# OpenAI-Compatible Tool Call Schemas (Function Calling)
# ============================================================

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "list_subagents",
            "description": "Returns the roster of available specialist sub-agents, their roles, and their underlying LLM models.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ask_subagent",
            "description": "Delegates a specific task or question to a specialized sub-agent (e.g. copywriter, creative, analyst, compliance).",
            "parameters": {
                "type": "object",
                "properties": {
                    "target_agent": {
                        "type": "string",
                        "description": "The target sub-agent name ('copywriter', 'creative', 'analyst', 'compliance')."
                    },
                    "instruction": {
                        "type": "string",
                        "description": "Specific, actionable instruction or query for the sub-agent."
                    },
                    "context": {
                        "type": "string",
                        "description": "Optional context, creative brief, or reference data."
                    }
                },
                "required": ["target_agent", "instruction"]
            }
        }
    }
]

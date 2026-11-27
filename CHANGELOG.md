# Changelog

All notable changes to the Brand Nexus A2A project will be documented in this file.

## [1.0.0] - 2026-11-27

### Added
- **Core Architecture:**
  - `A2AMessage` structured message protocol with typed intents (`TASK_DELEGATION`, `QUERY`, `RESPONSE`, `CRITIQUE`, `APPROVAL`, `BROADCAST`).
  - `MessageBus` synchronous/asynchronous event-driven routing hub with JSONL audit logger.
  - Universal OpenAI-compatible LLM client supporting OpenRouter, Claude, DeepSeek, and local Ollama/LM Studio endpoints.
- **Roles & Agents:**
  - `BrandManager` (Zavier orchestrator).
  - `CopywriterAgent` (DeepSeek-V3).
  - `CreativeAgent` (Claude 3.5 Sonnet / Flux prompts).
  - `AnalystAgent` (Local Qwen 2.5 7B via Ollama).
  - `ComplianceAgent` (Safety and trademark auditor).
- **Tools for AI Agents:**
  - `brand_nexus.tools.agent_tools` providing callable `ask_subagent`, `list_subagents`, and `broadcast_to_team`.
  - OpenAI-compatible Function Calling schema definitions (`TOOL_SCHEMAS`).
  - Standalone executable CLI `a2a_cli.py` for terminal/bash tool invocation by agentic systems.
- **Workflows:**
  - Direct delegation pipeline.
  - Round table brainstorming and multi-turn debate.
  - End-to-end multi-agent campaign pipeline.
- **Testing:**
  - Unit test suite covering routing, mock LLMs, pipelines, and protocol serialization (8/8 passing).

### Status
- Production Ready & Verified.

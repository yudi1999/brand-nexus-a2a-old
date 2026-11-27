# Brand Nexus A2A

> **Heterogeneous Multi-Agent Brand Orchestration & A2A Communication Tools**  
> Architected for autonomous coordination between specialized AI agents powered by diverse LLM engines (OpenRouter, local Ollama/LM Studio, Claude, DeepSeek).

---

## 🎯 Architecture Overview

Brand Nexus provides a lightweight, zero-bloat protocol for **Agent-to-Agent (A2A)** communication. Unlike monolithic multi-agent frameworks, Brand Nexus is designed from the ground up to support:
1. **Heterogeneous Models:** Each sub-agent runs on its optimal LLM (e.g. DeepSeek-V3 for copywriting, Claude 3.5 Sonnet for creative direction, Qwen 2.5 7B running locally on laptop RTX GPUs via Ollama, and GPT-4o-mini for compliance).
2. **Callable Tools for AI Agents:** Exposes dual interfaces — standard OpenAI-compatible function calling schemas and CLI tools — enabling manager agents (like Zavier) to autonomously discover peers and delegate work.
3. **Deterministic Message Bus & Audit Trail:** Structured message envelope (`A2AMessage`), typed intents (`TASK_DELEGATION`, `CRITIQUE`, `BROADCAST`), and JSONL audit logging.

```
                  ┌──────────────────────────────┐
                  │    ZAVIER (Brand Manager)    │
                  │ (Claude Sonnet / GPT-4o / AG)│
                  └──────────────┬───────────────┘
                                 │
                   [A2A Tool / Message Bus]
        ┌────────────────────────┼────────────────────────┐
        ▼                        ▼                        ▼
┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│  Copywriter  │         │   Creative   │         │Market Analyst│
│ (DeepSeek-V3)│         │(Claude Sonnet│         │(Ollama Local)│
└──────────────┘         └──────────────┘         └──────────────┘
```

---

## 🚀 Quick Start

### 1. Installation
Clone the repository and install requirements:
```bash
git clone https://github.com/yudi1999/brand-nexus-a2a.git
cd brand-nexus-a2a
pip install -r requirements.txt
```

### 2. Configure Environment
Copy configuration template:
```bash
cp config.example.json config.json
cp .env.example .env
```
Fill in your `OPENROUTER_API_KEY` or point `OLLAMA_API_BASE` to your local machine (`http://127.0.0.1:11434/v1`).

---

## 🛠️ Usage Modes

### Mode A: AI Agent Tool-Calling (CLI)
AI agents can invoke A2A capabilities directly from bash/terminal:
```bash
# Discover active agents & models
python3 a2a_cli.py list

# Delegate a task to the copywriter
python3 a2a_cli.py ask copywriter "Buat 3 opsi hook TikTok untuk parfum kopi pria"

# Delegate market research to the local Ollama agent
python3 a2a_cli.py ask analyst "Analisa kelemahan kompetitor di segmen streetwear lokal"

# Export OpenAI-compatible Function Calling schema
python3 a2a_cli.py schema
```

### Mode B: Direct Python Integration
```python
from brand_nexus.tools import ask_subagent, list_subagents

# Check active roster
print(list_subagents())

# Direct delegation
result = ask_subagent(
    target_agent="copywriter",
    instruction="Buatkan tagline brand teknologi minimalis",
    context="Target market: Gen-Z developers"
)
print(result)
```

### Mode C: Full Pipeline & Round Table
```bash
# Run full campaign workflow (Strategy -> Research -> Copy -> Visual -> Compliance)
python3 main.py pipeline --brand "AeroKicks" --brief "Sepatu lari ultra-ringan lokal"

# Run round table brainstorming
python3 main.py round-table --topic "Strategi re-branding Q3 2026"
```

---

## 🧪 Testing

Run test suite:
```bash
python3 -m unittest discover tests
```

---

## 📄 License
MIT License. Created by Yudi Pratama.

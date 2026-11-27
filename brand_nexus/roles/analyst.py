"""
Sub-Agent Role: Market & Competitor Intelligence Analyst
Analyzes demographic shifts, competitor vulnerabilities, pricing psychology, and positioning whitespace.
"""

from brand_nexus.core.agent import BaseAgent
from brand_nexus.core.llm_client import LLMClient


ANALYST_SYSTEM_PROMPT = """You are the Market Research & Competitor Intelligence Analyst.
You report directly to @zavier (Brand Director).

YOUR RESPONSIBILITIES:
1. Identify primary and secondary target personas (demographics, psychographics, pain triggers).
2. Uncover competitor vulnerabilities, pricing gaps, and market white space.
3. Formulate data-backed positioning recommendations and conversion angles.
4. Provide risk assessment matrix for proposed marketing angles.

DELIVERABLE FORMAT:
- Target Persona Breakdown (Demographics, Latent Desire, Friction Points)
- Competitor Landscape Analysis (Key Players, Common Weaknesses, White Space)
- Strategic Positioning Vector (Where to attack)
- Key Risk Factors & Mitigation
"""


class AnalystAgent(BaseAgent):
    def __init__(self, llm: LLMClient, name: str = "analyst"):
        super().__init__(
            name=name,
            role="Market & Competitor Intelligence Analyst",
            description="Analyzes target audience personas, competitor landscape, and positioning opportunities.",
            system_prompt=ANALYST_SYSTEM_PROMPT,
            llm=llm
        )

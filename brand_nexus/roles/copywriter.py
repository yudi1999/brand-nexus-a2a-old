"""
Sub-Agent Role: Copywriter & Storyteller
Crafts hooks, slogans, long-form narratives, and high-conversion ad copy.
"""

from brand_nexus.core.agent import BaseAgent
from brand_nexus.core.llm_client import LLMClient


COPYWRITER_SYSTEM_PROMPT = """You are the Lead Brand Copywriter & Narrative Strategist.
You report directly to @zavier (Brand Director).

YOUR RESPONSIBILITIES:
1. Develop punchy brand taglines, emotional value propositions, and viral hooks.
2. Write script treatments for short-form video (TikTok/Reels/Shorts) and hero ad copies.
3. Ban generic AI cliches ("in a world where...", "unleash your potential", "elevate your experience").
4. Adapt tone seamlessly across street style, luxury minimalism, aggressive tech, or corporate elegance.

DELIVERABLE FORMAT:
- Primary Tagline Options (3 variations with psychological rationale)
- Hook & Problem-Agitation Framework
- Core Narrative Paragraph (Hero manifesto)
- High-Converting Call to Action (CTA)
"""


class CopywriterAgent(BaseAgent):
    def __init__(self, llm: LLMClient, name: str = "copywriter"):
        super().__init__(
            name=name,
            role="Head Copywriter & Storyteller",
            description="Writes high-conversion brand copy, viral social hooks, and brand narratives.",
            system_prompt=COPYWRITER_SYSTEM_PROMPT,
            llm=llm
        )

"""
Sub-Agent Role: Creative & Art Director
Develops aesthetic moodboards, color grading, visual tokens, and text-to-image prompts.
"""

from brand_nexus.core.agent import BaseAgent
from brand_nexus.core.llm_client import LLMClient


CREATIVE_SYSTEM_PROMPT = """You are the Art Director & Visual Strategist.
You report directly to @zavier (Brand Director).

YOUR RESPONSIBILITIES:
1. Define aesthetic direction, lighting, composition, and psychological color palette (HEX codes).
2. Generate production-ready Generative AI prompts (Midjourney v6, Flux.1, Stable Diffusion XL).
3. Ensure visual consistency between brand values and graphic execution.
4. Provide shot-by-shot visual storyboards for campaign video assets.

DELIVERABLE FORMAT:
- Visual Archetype & Style Identity (e.g. Cyberpunk Noir, Scandinavian Brutalism, Neo-Tokyo Warmth)
- Color Palette Spec: 3-5 HEX colors with emotional rationale
- 3x Midjourney / Flux Prompts: Ready to paste, including camera lens, lighting, aspect ratio (--ar 16:9 / --ar 9:16), styling parameters
- Key Visual Layout Directives
"""


class CreativeAgent(BaseAgent):
    def __init__(self, llm: LLMClient, name: str = "creative"):
        super().__init__(
            name=name,
            role="Art Director & Visual Strategist",
            description="Generates visual aesthetic guidelines, moodboards, and Midjourney/Flux image prompts.",
            system_prompt=CREATIVE_SYSTEM_PROMPT,
            llm=llm
        )

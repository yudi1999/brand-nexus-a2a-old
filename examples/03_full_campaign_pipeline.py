#!/usr/bin/env python3
"""
Example 03: Full 5-Stage Autonomous Campaign Pipeline.
Produces complete brand dossier from market analysis to visual identity.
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
from brand_nexus.workflows import execute_campaign_pipeline
from brand_nexus.utils import print_banner


def main():
    print_banner()

    bus = MessageBus()
    bus.register_agent(BrandManager(llm=MockLLM("manager-engine"), name="zavier"))
    bus.register_agent(AnalystAgent(llm=MockLLM("ollama-qwen2.5"), name="analyst"))
    bus.register_agent(CopywriterAgent(llm=MockLLM("deepseek-v3"), name="copywriter"))
    bus.register_agent(CreativeAgent(llm=MockLLM("flux-director"), name="creative"))
    bus.register_agent(ComplianceAgent(llm=MockLLM("safety-auditor"), name="compliance"))

    print("[*] Running Autonomous Campaign Pipeline for 'AETHERIUM'...")
    package = execute_campaign_pipeline(
        bus=bus,
        brand_name="AETHERIUM AUDIO",
        target_industry="Premium Audiophile Acoustics",
        brief=(
            "Creating open-back planar magnetic headphones handcrafted from reclaimed titanium and walnut wood. "
            "Priced at $899. Target market: sound engineers, audiophiles, and discerning creators."
        )
    )

    markdown_dossier = package.to_markdown()
    print("\n" + "=" * 70)
    print("CAMPAIGN DOSSIER PREVIEW:")
    print("=" * 70)
    print(markdown_dossier[:800] + "\n\n... [truncated for display] ...")

    output_path = "aetherium_campaign_dossier.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown_dossier)
    print(f"\n[✓] Dossier exported to: {output_path}")


if __name__ == "__main__":
    main()

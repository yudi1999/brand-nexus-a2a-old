"""
Integration tests for the 5-Stage Autonomous Campaign Pipeline.
"""

import unittest
from brand_nexus.core.bus import MessageBus
from brand_nexus.core.llm_client import MockLLM
from brand_nexus.roles import (
    BrandManager,
    AnalystAgent,
    CopywriterAgent,
    CreativeAgent,
    ComplianceAgent
)
from brand_nexus.workflows import execute_campaign_pipeline, run_round_table


class TestPipelineIntegration(unittest.TestCase):
    def setUp(self):
        self.bus = MessageBus()
        self.bus.register_agent(BrandManager(llm=MockLLM("manager-mock"), name="zavier"))
        self.bus.register_agent(AnalystAgent(llm=MockLLM("analyst-mock"), name="analyst"))
        self.bus.register_agent(CopywriterAgent(llm=MockLLM("copywriter-mock"), name="copywriter"))
        self.bus.register_agent(CreativeAgent(llm=MockLLM("creative-mock"), name="creative"))
        self.bus.register_agent(ComplianceAgent(llm=MockLLM("compliance-mock"), name="compliance"))

    def test_campaign_pipeline_execution(self):
        package = execute_campaign_pipeline(
            bus=self.bus,
            brand_name="CYBERLUX",
            target_industry="Cybersecurity Apparel",
            brief="Premium tactical streetwear for security researchers and ethical hackers."
        )

        self.assertEqual(package.brand_name, "CYBERLUX")
        self.assertTrue(len(package.market_research) > 0)
        self.assertTrue(len(package.copywriting) > 0)
        self.assertTrue(len(package.visual_direction) > 0)
        self.assertTrue(len(package.compliance_audit) > 0)
        self.assertTrue(len(package.master_dossier) > 0)

        # Markdown serialization check
        md = package.to_markdown()
        self.assertIn("# BRAND CAMPAIGN MASTER DOSSIER: CYBERLUX", md)
        self.assertIn("EXECUTIVE MASTER SYNTHESIS", md)

    def test_round_table_execution(self):
        res = run_round_table(
            bus=self.bus,
            topic="Test Brainstorm Topic"
        )
        self.assertEqual(len(res["transcript"]), 4)
        self.assertTrue(len(res["manager_synthesis"]) > 0)


if __name__ == "__main__":
    unittest.main()

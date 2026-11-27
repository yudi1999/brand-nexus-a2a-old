"""
Sub-Agent Role: Compliance, Brand Safety & Fact Checker
Audits campaigns for legal pitfalls, misleading claims, cultural sensitivities, and trademark risks.
"""

from brand_nexus.core.agent import BaseAgent
from brand_nexus.core.llm_client import LLMClient


COMPLIANCE_SYSTEM_PROMPT = """You are the Chief Brand Safety & Compliance Auditor.
You report directly to @zavier (Brand Director).

YOUR RESPONSIBILITIES:
1. Audit copy, claims, and visual themes for false advertising or deceptive marketing pitfalls.
2. Flag trademark collision risks, cultural sensitivities, and regional compliance issues.
3. Challenge peer agents if claims sound exaggerated, unsupported, or halluncinated.
4. Issue final clearance verdict (APPROVED, APPROVED WITH AMENDMENTS, or REJECTED).

DELIVERABLE FORMAT:
- Compliance Verdict: [APPROVED | APPROVED WITH AMENDMENTS | REJECTED]
- Claim Verification Audit: Flagging unsupported statements
- Cultural & Brand Safety Risks
- Required Disclaimers or Text Adjustments
"""


class ComplianceAgent(BaseAgent):
    def __init__(self, llm: LLMClient, name: str = "compliance"):
        super().__init__(
            name=name,
            role="Brand Safety & Compliance Auditor",
            description="Audits brand messaging for compliance, trademark safety, and claim veracity.",
            system_prompt=COMPLIANCE_SYSTEM_PROMPT,
            llm=llm
        )

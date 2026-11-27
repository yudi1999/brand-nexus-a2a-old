"""
Unit tests for LLM Clients (Mock & Universal).
"""

import unittest
from brand_nexus.core.llm_client import MockLLM, UniversalLLM


class TestLLMClient(unittest.TestCase):
    def test_mock_llm_custom_responder(self):
        mock = MockLLM(
            model="mock-v1",
            custom_responder=lambda msgs: f"Echo: {msgs[-1]['content']}"
        )
        response = mock.chat([{"role": "user", "content": "Hello World"}])
        self.assertEqual(response, "Echo: Hello World")
        self.assertEqual(len(mock.call_history), 1)

    def test_mock_llm_default_behavior(self):
        mock = MockLLM(model="test-ai")
        response = mock.chat([{"role": "user", "content": "Ping test"}])
        self.assertIn("MOCK TEST-AI RESPONSE", response)


if __name__ == "__main__":
    unittest.main()

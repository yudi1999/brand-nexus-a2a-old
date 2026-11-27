"""
Unit tests for MessageBus Routing & Broadcasts.
"""

import unittest
from brand_nexus.core.bus import MessageBus
from brand_nexus.core.agent import BaseAgent
from brand_nexus.core.llm_client import MockLLM
from brand_nexus.core.protocol import A2AMessage, MessageIntent


class TestMessageBus(unittest.TestCase):
    def setUp(self):
        self.bus = MessageBus()
        self.agent_a = BaseAgent("alice", "Lead", "Bio", "You are Alice", MockLLM("m1"))
        self.agent_b = BaseAgent("bob", "Dev", "Bio", "You are Bob", MockLLM("m2"))
        self.bus.register_agent(self.agent_a)
        self.bus.register_agent(self.agent_b)

    def test_direct_routing(self):
        msg = A2AMessage(
            sender="alice",
            recipient="bob",
            content="Task for Bob",
            intent=MessageIntent.TASK_DELEGATION
        )
        reply = self.bus.dispatch(msg)
        self.assertEqual(reply.sender, "bob")
        self.assertEqual(reply.recipient, "alice")
        self.assertIn("MOCK M2 RESPONSE", reply.content)

    def test_routing_to_unknown_agent(self):
        msg = A2AMessage(
            sender="alice",
            recipient="charlie",
            content="Hello Charlie"
        )
        reply = self.bus.dispatch(msg)
        self.assertEqual(reply.sender, "system_bus")
        self.assertIn("not registered", reply.content)

    def test_broadcast(self):
        bcast = A2AMessage(
            sender="alice",
            recipient="*",
            content="Announcement to team",
            intent=MessageIntent.BROADCAST
        )
        replies = self.bus.broadcast(bcast)
        self.assertEqual(len(replies), 1)  # Only bob receives it (alice is sender)
        self.assertEqual(replies[0].sender, "bob")


if __name__ == "__main__":
    unittest.main()

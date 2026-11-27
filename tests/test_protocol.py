"""
Unit tests for A2A Message Protocol.
"""

import unittest
import time
from brand_nexus.core.protocol import A2AMessage, MessageIntent


class TestA2AProtocol(unittest.TestCase):
    def test_message_creation_and_serialization(self):
        msg = A2AMessage(
            sender="zavier",
            recipient="copywriter",
            intent=MessageIntent.TASK_DELEGATION,
            content="Create 3 taglines for sneaker brand.",
            context={"budget": 5000}
        )

        self.assertEqual(msg.sender, "zavier")
        self.assertEqual(msg.recipient, "copywriter")
        self.assertEqual(msg.intent, MessageIntent.TASK_DELEGATION)

        d = msg.to_dict()
        self.assertEqual(d["intent"], "TASK_DELEGATION")
        self.assertEqual(d["context"]["budget"], 5000)

        # Roundtrip JSON
        json_str = msg.to_json()
        reconstructed = A2AMessage.from_dict(d)
        self.assertEqual(reconstructed.id, msg.id)
        self.assertEqual(reconstructed.content, msg.content)
        self.assertEqual(reconstructed.intent, MessageIntent.TASK_DELEGATION)


if __name__ == "__main__":
    unittest.main()

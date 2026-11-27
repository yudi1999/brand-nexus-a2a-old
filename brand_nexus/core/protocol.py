"""
A2A Message Protocol & Data Contracts.
Provides structured message schemas, intent typing, and serialization.
"""

from dataclasses import dataclass, field, asdict
from enum import Enum
import json
import time
import uuid
from typing import Dict, Any, Optional


class MessageIntent(str, Enum):
    TASK_DELEGATION = "TASK_DELEGATION"  # Manager -> Worker task assignment
    QUERY = "QUERY"                      # Peer-to-peer or worker asking question
    RESPONSE = "RESPONSE"                # Direct answer to a query/task
    CRITIQUE = "CRITIQUE"                # Reviewing/challenging peer output
    APPROVAL = "APPROVAL"                # Final sign-off or clearance
    BROADCAST = "BROADCAST"              # Information shared with all agents


@dataclass
class A2AMessage:
    sender: str
    recipient: str
    content: str
    intent: MessageIntent = MessageIntent.RESPONSE
    thread_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    id: str = field(default_factory=lambda: f"msg_{uuid.uuid4().hex[:12]}")
    context: Dict[str, Any] = field(default_factory=dict)
    timestamp: float = field(default_factory=time.time)

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["intent"] = self.intent.value
        return data

    def to_json(self, indent: Optional[int] = None) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "A2AMessage":
        intent_val = data.get("intent", MessageIntent.RESPONSE.value)
        if isinstance(intent_val, str):
            intent = MessageIntent(intent_val)
        else:
            intent = intent_val

        return cls(
            id=data.get("id", f"msg_{uuid.uuid4().hex[:12]}"),
            thread_id=data.get("thread_id", "default"),
            sender=data["sender"],
            recipient=data["recipient"],
            intent=intent,
            content=data["content"],
            context=data.get("context", {}),
            timestamp=data.get("timestamp", time.time())
        )

"""
Task Delegation Workflow: Manager -> Sub-Agent direct assignment with context enrichment.
"""

from typing import Optional, Dict, Any
from brand_nexus.core.bus import MessageBus
from brand_nexus.core.protocol import A2AMessage, MessageIntent


def execute_delegation(
    bus: MessageBus,
    sender: str,
    target_agent: str,
    task: str,
    context: Optional[Dict[str, Any]] = None,
    thread_id: Optional[str] = None
) -> A2AMessage:
    """
    Sends a direct task from one agent to another and waits for output.
    """
    msg = A2AMessage(
        sender=sender,
        recipient=target_agent,
        intent=MessageIntent.TASK_DELEGATION,
        content=task,
        context=context or {},
        thread_id=thread_id or "delegation_thread"
    )
    return bus.dispatch(msg)

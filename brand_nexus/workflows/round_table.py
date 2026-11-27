"""
Round-Table Brainstorming Workflow:
Enables synchronous peer-to-peer discourse where each agent contributes iteratively.
"""

from typing import List, Dict, Any, Optional
from brand_nexus.core.bus import MessageBus
from brand_nexus.core.protocol import A2AMessage, MessageIntent


def run_round_table(
    bus: MessageBus,
    topic: str,
    participant_order: Optional[List[str]] = None,
    thread_id: Optional[str] = None
) -> Dict[str, Any]:
    """
    Executes a round-table discussion where each agent reads all prior responses
    before adding their specialized perspective.
    """
    tid = thread_id or f"rt_{int(round(1000))}"
    agents = participant_order or ["analyst", "copywriter", "creative", "compliance"]

    transcript: List[Dict[str, str]] = []
    accumulated_context = f"INITIAL BRAND BRIEF:\n{topic}\n\n"

    for agent_name in agents:
        prompt = (
            f"You are participating in a collaborative executive brand brainstorm.\n"
            f"Here is the discussion so far:\n\n{accumulated_context}\n"
            f"Provide your professional analysis and recommendations based strictly on your domain role."
        )

        msg = A2AMessage(
            sender="zavier",
            recipient=agent_name,
            intent=MessageIntent.QUERY,
            content=prompt,
            thread_id=tid
        )
        reply = bus.dispatch(msg)

        transcript.append({
            "agent": agent_name,
            "role": bus.get_agent(agent_name).role if bus.get_agent(agent_name) else "Unknown",
            "contribution": reply.content
        })

        accumulated_context += f"--- Contribution from @{agent_name.upper()} ---\n{reply.content}\n\n"

    # Manager summary
    summary_prompt = (
        f"You have overseen the round table for topic: '{topic}'.\n\n"
        f"FULL TRANSCRIPT:\n{accumulated_context}\n\n"
        f"Synthesize the key insights, resolve any conflicts between agents, and declare next actionable steps."
    )
    manager_msg = A2AMessage(
        sender="system",
        recipient="zavier",
        intent=MessageIntent.TASK_DELEGATION,
        content=summary_prompt,
        thread_id=tid
    )
    summary_reply = bus.dispatch(manager_msg)

    return {
        "thread_id": tid,
        "topic": topic,
        "transcript": transcript,
        "manager_synthesis": summary_reply.content
    }

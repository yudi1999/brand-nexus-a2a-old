"""
Agent-to-Agent Message Bus.
Central routing hub facilitating synchronous and asynchronous message exchange between agents.
Maintains full audit trails and supports event listeners.
"""

import json
from typing import Dict, List, Optional, Callable, Any
from brand_nexus.core.protocol import A2AMessage, MessageIntent
from brand_nexus.core.agent import BaseAgent


class MessageBus:
    """
    Synchronous event-driven routing hub for multi-agent ecosystems.
    Handles point-to-point dispatch, broadcasts, and persistent audit logging.
    """
    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}
        self._log: List[A2AMessage] = []
        self._listeners: List[Callable[[A2AMessage], None]] = []

    def register_agent(self, agent: BaseAgent):
        """Registers an agent into the routing directory."""
        key = agent.name.lower().strip()
        self._agents[key] = agent

    def get_agent(self, name: str) -> Optional[BaseAgent]:
        """Fetches an agent instance by name."""
        return self._agents.get(name.lower().strip())

    def list_agents(self) -> List[Dict[str, str]]:
        """Returns roster of all active registered agents."""
        return [
            {
                "name": a.name,
                "role": a.role,
                "description": a.description,
                "model": a.llm.model
            }
            for a in self._agents.values()
        ]

    def add_listener(self, listener_fn: Callable[[A2AMessage], None]):
        """Attaches an observer callback for every dispatched message."""
        self._listeners.append(listener_fn)

    def _notify(self, msg: A2AMessage):
        for listener in self._listeners:
            try:
                listener(msg)
            except Exception:
                pass

    def dispatch(self, message: A2AMessage) -> A2AMessage:
        """
        Dispatches a message to target recipient, records history, and returns agent reply.
        """
        self._log.append(message)
        self._notify(message)

        recipient_key = message.recipient.lower().strip()
        recipient_agent = self._agents.get(recipient_key)

        if not recipient_agent:
            err_msg = A2AMessage(
                thread_id=message.thread_id,
                sender="system_bus",
                recipient=message.sender,
                intent=MessageIntent.RESPONSE,
                content=f"[ROUTING ERROR]: Recipient @{message.recipient} is not registered in MessageBus.",
                context={"error_code": "AGENT_NOT_FOUND"}
            )
            self._log.append(err_msg)
            self._notify(err_msg)
            return err_msg

        reply = recipient_agent.process_message(message)
        self._log.append(reply)
        self._notify(reply)
        return reply

    def broadcast(self, message: A2AMessage) -> List[A2AMessage]:
        """
        Broadcasts a message to all registered agents except the sender.
        """
        replies: List[A2AMessage] = []
        self._log.append(message)
        self._notify(message)

        sender_key = message.sender.lower().strip()
        for name, agent in self._agents.items():
            if name == sender_key:
                continue

            agent_msg = A2AMessage(
                thread_id=message.thread_id,
                sender=message.sender,
                recipient=name,
                intent=message.intent,
                content=message.content,
                context=message.context
            )
            reply = agent.process_message(agent_msg)
            self._log.append(reply)
            self._notify(reply)
            replies.append(reply)

        return replies

    def get_thread(self, thread_id: str) -> List[A2AMessage]:
        """Filters message log by thread_id."""
        return [m for m in self._log if m.thread_id == thread_id]

    def export_history(self, filepath: str):
        """Exports full interaction logs to JSON."""
        data = [m.to_dict() for m in self._log]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dumps(data, f, indent=2)

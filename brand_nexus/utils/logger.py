"""
Audit logger for A2A communication bus.
"""

import json
import os
import time
from brand_nexus.core.protocol import A2AMessage


class BusAuditLogger:
    def __init__(self, log_path: str = "a2a_audit_log.jsonl"):
        self.log_path = log_path

    def __call__(self, msg: A2AMessage):
        try:
            line = json.dumps(msg.to_dict()) + "\n"
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(line)
        except Exception:
            pass

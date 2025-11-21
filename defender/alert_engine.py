"""
Simple alert engine that triggers warnings based on rules.
"""

import json

RULES = {
    "unexpected_system": ["Windows XP", "UnknownOS"]
}

def check_alerts():
    with open("../simulator/c2_logs.jsonl") as f:
        for line in f:
            entry = json.loads(line)
            system = entry["system"]

            if system in RULES["unexpected_system"]:
                print(f"[ALERT] Suspicious OS detected from agent {entry['agent_id']}")

if __name__ == "__main__":
    check_alerts()

import json
import os

def parse_logs():
    # Get absolute path to project root
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    LOG_FILE = os.path.join(BASE_DIR, "simulator", "c2_logs.jsonl")

    if not os.path.exists(LOG_FILE):
        print(f"[!] Log file not found: {LOG_FILE}")
        print("[!] Make sure the C2 server has received at least one beacon.")
        return

    with open(LOG_FILE, "r") as f:
        for line in f:
            entry = json.loads(line)
            print(f"[Agent] {entry['agent_id']} checked in at {entry['received_at']}")

if __name__ == "__main__":
    parse_logs()

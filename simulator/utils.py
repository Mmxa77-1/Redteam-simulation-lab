"""
Utility functions shared across multiple modules.
"""

import json
import time

def save_json(path, data):
    """Save dictionary as formatted JSON."""
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def append_log(path, data):
    """Append JSON dictionary as a single JSON line."""
    with open(path, "a") as f:
        f.write(json.dumps(data) + "\n")

def timestamp():
    """Return readable timestamp."""
    return time.ctime()

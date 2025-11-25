from pathlib import Path
from datetime import datetime

def analyze_logs(log_path="/var/log/auth.log"):
    data = {
        "failed_by_ip": {},
        "failed_by_user": {},
        "total_failed": 0,
    }

    if not Path(log_path).exists():
        return data

    with open(log_path) as f:
        for line in f:
            if "Failed password" in line:
                data["total_failed"] += 1

    return data

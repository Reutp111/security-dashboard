import os
import subprocess

def check_firewall():
    try:
        status = subprocess.getoutput("ufw status 2>/dev/null")
        if "inactive" in status:
            return False
        return True
    except Exception:
        return False

def run_hardening_checks():
    issues = []

    if not check_firewall():
        issues.append("Firewall inactive")

    return {
        "issues": issues
    }

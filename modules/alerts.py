def check_alerts(hardening, logs):
    alerts = []

    if "Firewall inactive" in hardening["issues"]:
        alerts.append("Firewall is OFF – high risk")

    if logs["total_failed"] >= 20:
        alerts.append("Possible brute force attack detected")

    if not alerts:
        alerts.append("No alerts — system OK")

    return alerts

from modules.hardening import run_hardening_checks
from modules.logs import analyze_logs
from modules.alerts import check_alerts

def main():
    print("\n===== Security Dashboard =====\n")

    hardening_results = run_hardening_checks()
    log_results = analyze_logs()
    alerts = check_alerts(hardening_results, log_results)

    print("\n=== Summary ===")
    print(f"Hardening Issues: {hardening_results['issues']}")
    print(f"Failed SSH Attempts: {log_results['total_failed']}")

    print("\n=== Alerts ===")
    for a in alerts:
        print(" - " + a)

if __name__ == "__main__":
    main()

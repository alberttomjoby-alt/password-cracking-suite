import os


def generate_report(data):
    report = "\n===== PASSWORD SECURITY REPORT =====\n\n"

    for entry in data:
        report += f"User: {entry['user']}\n"
        report += f"Password Found: {entry['password']}\n"
        report += f"Time: {entry['time']} sec\n"
        report += f"Strength: {entry['strength']}\n"
        report += f"Entropy: {entry['entropy']}\n"
        report += "-" * 40 + "\n"

    os.makedirs("reports", exist_ok=True)

    with open("reports/report.txt", "w") as f:
        f.write(report)

    return report

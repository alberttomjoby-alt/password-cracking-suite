import os

def generate_report(data):
    reports_dir = os.path.join(os.getcwd(), "reports")
    os.makedirs(reports_dir, exist_ok=True)

    path = os.path.join(reports_dir, "report.txt")

    report = "\n===== PASSWORD SECURITY REPORT =====\n\n"

    for d in data:
        report += f"User: {d['user']}\n"
        report += f"Password Found: {d['password']}\n"
        report += f"Time: {d['time']} sec\n"
        report += f"Strength: {d['strength']}\n"
        report += f"Entropy: {d['entropy']}\n"
        report += "-"*40 + "\n"

    with open(path, "w") as f:
        f.write(report)

    return report

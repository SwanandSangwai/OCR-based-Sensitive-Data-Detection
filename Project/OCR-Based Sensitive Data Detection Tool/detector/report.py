# import os
# from datetime import datetime

# def generate_report(file_path, text, alerts):
#     os.makedirs("reports", exist_ok=True)

#     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     report_name = f"report_{timestamp}.txt"
#     report_path = os.path.join("reports", report_name)

#     with open(report_path, "w", encoding="utf-8") as f:
#         f.write("OCR-Based Sensitive Data Detection Report\n")
#         f.write("=" * 45 + "\n\n")

#         f.write(f"Scanned File: {file_path}\n")
#         f.write(f"Scan Time : {timestamp}\n\n")

#         f.write("Detected Alerts:\n")
#         if alerts:
#             for alert in alerts:
#                 f.write(f"- {alert}\n")
#         else:
#             f.write("No sensitive data detected\n")

#         f.write("\nExtracted Text:\n")
#         f.write("-" * 30 + "\n")
#         f.write(text)

#     return report_path


import os
from datetime import datetime

def generate_report(file_path, text, alerts):
    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = os.path.join(report_dir, f"report_{timestamp}.txt")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("OCR-Based Sensitive Data Detection Report\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Scanned File: {file_path}\n\n")

        f.write("Detected Sensitive Data:\n")
        if not alerts:
            f.write("No sensitive data found.\n")
        else:
            for alert in alerts:
                f.write(
                    f"Line {alert['line']}: "
                   
                )

        f.write("\n--- Extracted Text ---\n")
        f.write(text)

    return report_path


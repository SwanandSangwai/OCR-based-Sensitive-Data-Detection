# from detector.scanner import scan_image
import json
import os
from detector.scanner import scan_file
from detector.report import generate_report

# from detector.scanner import scan_image


# file_path = "input_files/test.png"
# text, alerts = scan_image(file_path)

# if alerts:
#     print("[ALERT] Sensitive data detected:")
#     for a in alerts:
#         print("-", a)
# else:
#     print("No sensitive data detected")

# report = {
#     "file": file_path,
#     "alerts": alerts
# }

# with open("reports/report.json", "w") as f:
#     json.dump(report, f, indent=4)


# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# file_path = os.path.join(BASE_DIR, "input_files", "test.png")

# print("Using file:", file_path)

# if file_path.endswith(".pdf"):
#     text, alerts = scan_file(file_path)
# else:
#     text, alerts = scan_image(file_path)

# print(text)
# print(alerts)
# from detector.report import generate_report
# report_path = generate_report(file_path, text, alerts)
# print(f"\nReport saved at: {report_path}")






BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "input_files", "ticket.pdf")

print("Using file:", file_path)

# 🔥 ALWAYS use scan_file
text, alerts = scan_file(file_path)

print("\n--- Extracted Text ---")
print(text)

print("\n--- Alerts ---")
print(alerts)

report_path = generate_report(file_path, text, alerts)
print(f"\nReport saved at: {report_path}")



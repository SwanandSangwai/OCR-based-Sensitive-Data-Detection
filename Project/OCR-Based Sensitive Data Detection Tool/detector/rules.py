# import re

# def detect_sensitive_data(text):
#     alerts = []

#     if re.search(r'password\s*[:=]', text, re.IGNORECASE):
#         alerts.append("Password Exposure")

#     if re.search(r'\b[2-9]\d{3}\s?\d{4}\s?\d{4}\b', text):
#         alerts.append("Aadhaar Number Detected")

#     if re.search(r'[A-Z]{5}[0-9]{4}[A-Z]', text):
#         alerts.append("PAN Number Detected")

#     if re.search(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text):
#         alerts.append("Email Address Detected")

#     return alerts


import re

def detect_sensitive_data(text):
    alerts = []

    rules = {
        "Email Address": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        "Phone Number": r"\b[6-9]\d{9}\b",
        "Credit Card Number": r"\b(?:\d[ -]*?){13,16}\b",
        "Aadhaar Number": r"\b[2-9]\d{3}\s?\d{4}\s?\d{4}\b"
    }

    lines = text.splitlines()

    for line_no, line in enumerate(lines, start=1):
        for label, pattern in rules.items():
            matches = re.findall(pattern, line)
            for match in matches:
                alerts.append({
                    "line": line_no,
                    "type": label,
                    # "value": match
                })

    return alerts

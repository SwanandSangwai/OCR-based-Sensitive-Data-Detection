from detector.preprocess import preprocess_image
from detector.ocr_engine import extract_text
from detector.rules import detect_sensitive_data
from detector.file_loader import load_file

def scan_image(path):
    image = preprocess_image(path)
    text = extract_text(image)
    findings = detect_sensitive_data(text)
    return text, findings

# def scan_file(file_path):
#     images = load_file(file_path)

#     full_text = ""
#     all_alerts = []

#     for img in images:
#         processed = preprocess_image(img)
#         text = extract_text(processed)
#         alerts = detect_sensitive_data(text)

#         full_text += text + "\n"
#         all_alerts.extend(alerts)

#     return full_text, list(set(all_alerts))

def scan_file(file_path):
    images = load_file(file_path)
    full_text = ""
    alerts = []

    for img in images:
        processed = preprocess_image(img)
        text = extract_text(processed)
        full_text += text + "\n"
        alerts.extend(detect_sensitive_data(text))

    return full_text, alerts
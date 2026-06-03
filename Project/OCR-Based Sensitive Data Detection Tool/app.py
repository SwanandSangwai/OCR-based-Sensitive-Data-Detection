import os
from flask import Flask, render_template, request
from detector.scanner import scan_file
from detector.report import generate_report

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    text = None
    alerts = None
    report_path = None

    if request.method == "POST":
        file = request.files.get("file")

        if file and file.filename:
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(file_path)

            text, alerts = scan_file(file_path)
            report_path = generate_report(file_path, text, alerts)

    return render_template(
        "index.html",
        text=text,
        alerts=alerts,
        report_path=report_path
    )

if __name__ == "__main__":
    app.run(debug=True)

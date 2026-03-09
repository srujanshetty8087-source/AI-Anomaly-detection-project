from flask import Flask, render_template
from model import detect_anomaly
import smtplib

app = Flask(__name__)

# Email notification function
def send_email():

    sender = "your_email@gmail.com"
    receiver = "doctor@gmail.com"

    message = """Subject: Patient Health Alert

An anomaly has been detected in patient vitals.
Please check the monitoring dashboard.
"""

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, "your_password")
        server.sendmail(sender, receiver, message)
        server.quit()

        print("Email alert sent successfully")

    except:
        print("Email sending failed")


@app.route("/")
def home():

    data, anomalies = detect_anomaly()

    # send email if anomaly detected
    if len(anomalies) > 0:
        send_email()

    return render_template(
        "index.html",
        data=data.to_html(),
        anomalies=anomalies.to_html()
    )


if __name__ == "__main__":
    app.run(debug=True)
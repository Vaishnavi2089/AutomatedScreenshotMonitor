import pyautogui
import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
from datetime import datetime

# -----------------------------
# EMAIL SETTINGS
# -----------------------------
from dotenv import load_dotenv
import os

load_dotenv()  # <-- This loads .env into Python automatically



EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
SEND_TO = os.getenv("SEND_TO")

# -----------------------------
# FUNCTION: TAKE SCREENSHOT
# -----------------------------
def take_screenshot():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"screenshot_{timestamp}.png"
    image = pyautogui.screenshot()
    image.save(filename)
    print(f"[✔] Screenshot saved: {filename}")
    return filename

# -----------------------------
# FUNCTION: SEND EMAIL
# -----------------------------
def send_email(filename):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = SEND_TO
    msg['Subject'] = "Automated Screenshot"

    body = "Here is the latest screenshot."
    msg.attach(MIMEText(body, 'plain'))

    # Attach file
    attachment = open(filename, "rb")
    part = MIMEBase('application', 'octet-stream')
    part.set_payload((attachment).read())
    encoders.encode_base64(part)
    part.add_header('Content-Disposition', f"attachment; filename= {filename}")
    msg.attach(part)

    # Send email
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    server.send_message(msg)
    server.quit()

    print(f"[✔] Email sent with screenshot: {filename}")

# -----------------------------
# MAIN LOOP
# -----------------------------
if __name__ == "__main__":
    print("🔄 Screenshot monitor started. Taking screenshots every 30 minutes...")

    while True:
        file = take_screenshot()
        send_email(file)
        print("⏳ Waiting 30 minutes...\n")
        time.sleep(1800)  # 30 minutes = 1800 seconds

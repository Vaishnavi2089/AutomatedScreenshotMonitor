# Automated Screenshot Monitor (Python)

This project automatically takes screenshots at regular intervals and emails them to a specified recipient.  
It is useful for monitoring tasks, tracking work sessions, or logging screen activity during long-running processes.

---

## 📌 Features

- Automatically captures screenshots every 30 minutes  
- Saves screenshots with timestamps  
- Sends each screenshot via email  
- Uses `.env` file to securely store email credentials  
- Fully automated loop with status logs in terminal  

---

## 📁 Project Structure

AutomatedScreenshotMonitor/
│── main.py
│── .env # NOT uploaded (contains email credentials)
│── .gitignore
│── requirements.txt
│── screenshot_*.png # ignored by git
│── venv/ # ignored

🛠 Technologies Used
Python 3
pyautogui (for screenshots)
smtplib & email.mime (for email sending)
python-dotenv (for loading env variables)


📬 Output
Each cycle:
Screenshot is saved:
screenshot_2025-12-05_23-22-15.png
Email is sent with the screenshot attached.
Program waits 30 minutes and repeats.

🤝 Contributing
Feel free to fork and improve this tool!
You can add features like:
Change interval duration
Cloud upload
GUI interface
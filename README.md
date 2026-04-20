🛡️ Smart Gate Security & Automated ANPR System
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![YOLOv11](https://img.shields.io/badge/YOLO-v11-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Cloud-red)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-Sheets_API-green)
![Telegram API](https://img.shields.io/badge/IoT-Telegram_Bot-blue)


An Edge-to-Cloud Automatic Number Plate Recognition (ANPR) system designed for the University of Engineering and Applied Sciences (UEAS), Swat. This project replaces traditional manual security logbooks with a fully automated, AI-powered, real-time monitoring system.

📖 Project Overview

Traditional security systems depend on manual record-keeping, which can lead to human error, inefficiency, and security vulnerabilities. This project presents a smart AI-based solution that automates vehicle monitoring using computer vision and cloud integration.

The system is specifically optimized for Pakistani vehicle license plates, ensuring better detection accuracy by considering local formats and styles.

It follows a Two-Brain Architecture:

Edge Node (Local System):
Performs real-time number plate detection using YOLOv11 and EasyOCR
Cloud Dashboard:
A Streamlit-based web application that allows administrators to manage and authorize vehicles remotely

Both components are synchronized through Google Cloud, while a Telegram Bot ensures instant alert notifications.

✨ Key Features
🔍 Custom Object Detection
Fine-tuned YOLOv11 model for Pakistani number plates
🔤 Optical Character Recognition (OCR)
EasyOCR for accurate text extraction
☁️ Serverless Cloud Logging
Real-time logging using Google Sheets API
🚨 Instant IoT Alerts
Unauthorized vehicles trigger Telegram notifications
📱 Remote Admin Panel
Streamlit dashboard for managing vehicle access
🏗️ System Architecture

The system operates through the following pipeline:

Video Capture
OpenCV captures live video from the camera
AI Processing
YOLOv11 detects license plates
EasyOCR extracts text
Authorization Check
Extracted plate is matched with authorized records
Cloud Synchronization
Data (Date, Time, Plate Number, Status) is stored in Google Sheets
Alert System
Unknown vehicles trigger instant Telegram alerts
💻 Tech Stack
🔹 Computer Vision
OpenCV
YOLOv11 (Ultralytics)
EasyOCR
🔹 Backend & Cloud
Python
gspread
Google Cloud (IAM & Sheets API)
🔹 Frontend
Streamlit (Web Dashboard)
🔹 IoT / Notifications
Telegram Bot API (requests)
 How to Run Locally
1️⃣ Clone the Repository
git clone https://github.com/AizazKhan-AI/gate-security-dashboard.git
cd gate-security-dashboard
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Run the Detection System
python master_detector.py
 Conclusion

This project demonstrates how Artificial Intelligence, Cloud Computing, and IoT can be integrated to build a smart, efficient, and scalable security system. It eliminates manual work, improves accuracy, and enables real-time monitoring, making it ideal for universities, offices, and secure environments.

🤝 Collaboration & Contact

I am open to collaborations, project development, and technical discussions in the fields of Artificial Intelligence, Computer Vision, and Automation Systems.

If you would like to collaborate or need any help, feel free to reach out:

 muhammmadaizaz632@gmail.com

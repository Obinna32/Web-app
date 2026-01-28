# QR Code Generator Web App (Flask)

A simple web-based QR Code Generator built with **Python (Flask)** and **HTML/CSS**.  
Users can enter any text or URL through a web interface and instantly generate a QR code.

---

## 🚀 Features

- Generate QR codes from text or URLs
- Web-based user interface (frontend)
- Backend powered by Flask
- QR codes generated dynamically
- Beginner-friendly project structure

---

## 🧰 Technologies Used

- Python
- Flask
- qrcode (with Pillow)
- HTML & CSS

---

## 📁 Project Structure

qr_web_app/
│
├── app.py
├── templates/
│ └── index.html
└── static/
└── qr_codes/
└── qr.png


---

## 📦 Requirements

- Python 3.7 or higher
- Flask
- qrcode library

---

## 🔧 Installation & Setup

1. **Clone the repository**
   In any terminal, type
   git clone https://github.com/Obinna32/Web-app.git

   cd Web-app

2. Install dependencies
pip install flask qrcode[pil]


##▶️ Running the Application
Start the Flask server:
python app.py

Open your browser and visit:
http://127.0.0.1:5000/


🧪 How It Works
User enters text or a URL in the input field

Form sends data to the Flask backend

Flask generates a QR code using the qrcode library

The QR image is saved in the static/qr_codes folder

The generated QR code is displayed on the webpage

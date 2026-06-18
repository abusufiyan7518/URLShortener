# 🔗 URL Shortener

A full-featured URL Shortener web application built with **Flask**, **SQLite**, **SQLAlchemy**, **Bootstrap**, and **QR Code generation**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Framework-black?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-Markup-orange?logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-Styling-blue?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow?logo=javascript)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap)

---

## ✨ Features

- ✅ Shorten long URLs
- ✅ Redirect short URLs to their original destination
- ✅ URL validation
- ✅ Click analytics
- ✅ QR code generation
- ✅ URL history
- ✅ Delete URLs
- ✅ Dashboard analytics
  - Total URLs
  - Total clicks
  - Most popular URL
- ✅ Recent URLs section
- ✅ Responsive Bootstrap UI

---

## 🛠️ Tech Stack

| Layer        | Technology       |
|--------------|------------------|
| Backend      | Python, Flask    |
| Database     | SQLite           |
| ORM          | SQLAlchemy       |
| Frontend     | HTML, CSS, Bootstrap 5 |
| QR Codes     | `qrcode` library |

---

## 📁 Project Structure

CodeAlpha_URLShortener/
│
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   │
│   ├── index.html
│   ├── history.html
│
├── static/
│   │
│   ├── style.css
│   │
│   └── qr_codes/
│       └── (generated QR images)
│
├── screenshots/
│   │
│   ├── home.jpg
│   ├── view_history.jpg
│   ├── qr.jpg
│
└── instance/
    └── urls.db

---

## ⚙️ Installation

### 1. Clone the repository
\```bash
git clone https://github.com/abusufiyan7518/CodeAlpha_URLShortener.git
\```

### 2. Move into the project directory
\```bash
cd CodeAlpha_URLShortener
\```

### 3. Install dependencies
\```bash
pip install -r requirements.txt
\```

### 4. Run the application
\```bash
python app.py
\```

The app will be available at `http://127.0.0.1:5000/`.

---

## 📸 Screenshots

### Home Page
![Home Page](screenshots/home.jpg)

### QR Code Generation
![QR Code](screenshots/qr.jpg)

### History Page
![History](screenshots/view_history.jpg)

---

## 🚀 Future Improvements

- [ ] User authentication
- [ ] Custom short URLs
- [ ] Export history to CSV
- [ ] Dark mode
- [ ] Public deployment

---

## 🎓 Internship Task

**CodeAlpha Backend Development Internship**
Task 1: URL Shortener

---

## 👤 Author

**Abusufiyan**
GitHub: [@abusufiyan7518](https://github.com/abusufiyan7518)
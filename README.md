# 🔗 URL Shortener

A full-featured URL Shortener web application built with **Flask**, **SQLite**, **SQLAlchemy**, **Bootstrap**, and **QR Code generation**.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Bootstrap](https://img.shields.io/badge/UI-Bootstrap%205-purple)
![License](https://img.shields.io/badge/License-MIT-green)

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

\```text
CodeAlpha_URLShortener/
├── app.py
├── models.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   ├── history.html
│   └── 404.html
├── static/
│   ├── style.css
│   └── qr_codes/
└── screenshots/
    ├── home.jpg
    ├── view_history.jpg
    └── qr.jpg
\```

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
# Secure Login System

## Overview

The Secure Login System is a Flask-based web application that provides secure user authentication using hashed passwords and session management. The application demonstrates best practices for protecting user accounts from common attacks such as password theft and SQL injection.

---

## Features

- User Registration
- Secure Login
- Password Hashing using bcrypt
- Input Validation
- SQL Injection Protection using SQLAlchemy ORM
- Session Management using Flask-Login
- Logout Functionality
- SQLite Database

---

## Technologies Used

- Python
- Flask
- Flask-Login
- Flask-Bcrypt
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS

---

## Folder Structure

```
secure_login_system/
│
├── app.py
├── config.py
├── database.db
├── requirements.txt
├── README.md
├── REPORT.md
├── PROJECT_STRUCTURE.md
│
├── extensions.py
│
├── models/
│   └── user.py
│
├── routes/
│   └── auth.py
│
├── templates/
│   ├── base.html
│   ├── register.html
│   ├── login.html
│   └── dashboard.html
│
├── static/
│   └── style.css
│
└── utils/
    └── validators.py
```

---

## Installation

1. Create a virtual environment

```
python -m venv venv
```

2. Activate the virtual environment

Windows:

```
venv\Scripts\activate
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Run the project

```
python app.py
```

5. Open

```
http://127.0.0.1:5000
```

---

## Future Improvements

- Email Verification
- Password Reset
- Two-Factor Authentication
- Account Lockout after Multiple Failed Attempts
- CAPTCHA Protection

---

# Secure Login System

## Abstract

The Secure Login System is a web application developed using Flask that provides secure user authentication. The application stores passwords using bcrypt hashing instead of plain text and manages authenticated sessions securely using Flask-Login. SQLAlchemy ORM is used to prevent SQL injection attacks while interacting with the SQLite database.

---

# Introduction

Authentication is an essential component of modern web applications. Storing passwords securely and protecting users from common attacks are fundamental security requirements. This project demonstrates a secure authentication system implementing password hashing, session management, and secure database interaction.

---

# Problem Statement

Many web applications are vulnerable to attacks because of insecure password storage and unsafe database queries. The objective of this project is to develop a secure login system that protects user credentials and prevents unauthorized access.

---

# Objectives

- Develop a secure registration system.
- Implement user authentication.
- Store passwords securely using bcrypt.
- Prevent SQL injection attacks.
- Maintain secure user sessions.
- Allow users to logout safely.

---

# Technologies Used

- Python
- Flask
- Flask-Bcrypt
- Flask-Login
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS

---

# System Architecture

User

↓

Registration/Login Form

↓

Flask Application

↓

Validation

↓

SQLite Database

↓

Dashboard

---

# Database Design

Table: users

| Field | Type |
|------|------|
| id | Integer |
| username | String |
| email | String |
| password | String (Hashed) |

---

# Password Hashing

Passwords are never stored in plain text. Before storing a password, bcrypt generates a secure hash. During login, bcrypt compares the entered password with the stored hash.

---

# SQL Injection Prevention

The application uses SQLAlchemy ORM instead of raw SQL queries. ORM automatically creates parameterized queries, preventing SQL injection attacks.

Example attack tested:

```
' OR 1=1 --
```

The attack fails and authentication is denied.

---

# Session Management

Flask-Login maintains user sessions after successful authentication. Protected routes require login, and users are redirected to the login page if they attempt unauthorized access.

---

# Testing Performed

✔ Registration

✔ Duplicate Username

✔ Duplicate Email

✔ Password Hashing

✔ Login

✔ Invalid Password

✔ SQL Injection Test

✔ Session Management

✔ Logout

---

# Conclusion

The project successfully implements a secure login system using modern authentication techniques. Password hashing, secure session management, and ORM-based database interaction significantly improve application security.

---

# Future Scope

- Two-Factor Authentication
- Password Reset
- Email Verification
- CAPTCHA
- Login Rate Limiting
- Account Locking
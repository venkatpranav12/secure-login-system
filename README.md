# secure-login-system
Secure Login Web Application using Python Flask and bcrypt
# 🔐 SECURE LOGIN SYSTEM
### 🛡️ Secure Authentication | Password Protection | Web Application Security

<div align="center">

![Secure Login Banner](https://capsule-render.vercel.app/api?type=venom&height=220&color=0:020617,50:0f172a,100:0891b2&text=SECURE%20LOGIN%20SYSTEM&fontColor=ffffff&fontSize=42&fontAlignY=45&desc=Authenticate%20Safely.%20Protect%20Every%20Account.&descSize=16&descAlignY=65)

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?style=for-the-badge&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite)
![Security](https://img.shields.io/badge/Cybersecurity-Authentication-00C853?style=for-the-badge)

![Status](https://img.shields.io/badge/Project-Educational-blue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**🚀 A secure, beginner-friendly authentication system built with Python Flask and essential cybersecurity practices.**

</div>

---

## 🌟 About The Project

**Secure Login System** is a Python Flask-based web application designed to demonstrate how secure authentication works in modern web applications.

It implements essential security mechanisms to protect user credentials, prevent common web vulnerabilities, and manage authenticated sessions.

The project focuses on building a strong foundation in **Web Application Security, Authentication, and Secure Coding Practices.**

### 🎯 Project Objectives

- 🔐 Implement secure user authentication.
- 🔒 Protect passwords using bcrypt hashing.
- 🛡️ Prevent SQL injection attacks.
- ⚡ Protect forms against CSRF attacks.
- 🚫 Restrict excessive login attempts.
- 👤 Manage secure user sessions.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 👤 User Registration | Create new user accounts securely. |
| 🔑 User Login | Authenticate registered users. |
| 🔒 bcrypt Hashing | Store passwords as secure hashes. |
| 🛡️ SQL Injection Protection | Use parameterized SQL queries. |
| ⚡ CSRF Protection | Protect form submissions using CSRF tokens. |
| 🚦 Rate Limiting | Restrict repeated login attempts. |
| 🍪 Session Management | Maintain authenticated user sessions. |
| 🚪 Secure Logout | End authenticated sessions. |
| 🌑 Dark UI | Modern cybersecurity-themed interface. |

---

## 🧰 Tech Stack

<div align="center">

| Technology | Purpose |
|---|---|
| 🐍 Python | Backend programming |
| 🌶️ Flask | Web application framework |
| 🗄️ SQLite | Database management |
| 🔐 bcrypt | Password hashing |
| 🛡️ Flask-WTF | CSRF protection |
| 🚦 Flask-Limiter | Login rate limiting |
| 🎨 HTML5 & CSS3 | Frontend development |

</div>

---

## 🏗️ Authentication Workflow

```mermaid
flowchart TD
    A["👤 User Registration"] --> B["✅ Input Validation"]
    B --> C["🔐 bcrypt Password Hashing"]
    C --> D["🗄️ Database Storage"]
    D --> E["🔑 User Login"]
    E --> F["🔍 Password Verification"]
    F --> G{"Authentication Successful?"}
    G -->|Yes| H["🍪 Secure Session"]
    H --> I["📊 User Dashboard"]
    I --> J["🚪 Logout"]
    G -->|No| K["❌ Login Error"]
    K --> E
```

---

## 🔒 Security Implementation

### 1. Password Security
- Uses bcrypt for password hashing.
- Never stores plaintext passwords.
- Verifies passwords using secure hash verification.

### 2. SQL Injection Prevention
- Uses parameterized SQL statements.
- Avoids unsafe SQL string concatenation.
- Validates user inputs.

### 3. CSRF Protection
- Integrates Flask-WTF.
- Uses CSRF tokens to protect form submissions.

### 4. Login Rate Limiting
- Uses Flask-Limiter.
- Restricts repeated login attempts.
- Helps reduce brute-force login attempts.

### 5. Session Security
- Uses Flask session management.
- Configures security-related cookie settings.
- Provides logout functionality.

---

## 📂 Project Structure

```text
secure-login-system/
│
├── 📄 app.py
├── 📄 database.py
├── 📄 security.py
├── 📄 requirements.txt
├── 📄 .gitignore
│
├── 📁 templates/
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
│
└── 📁 static/
    └── style.css
```

---

## ⚙️ Installation & Setup

### Step 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/secure-login-system.git
```

### Step 2️⃣ Navigate to the Project

```bash
cd secure-login-system
```

### Step 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### Step 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5️⃣ Configure Environment Variables

Set a strong, randomly generated Flask secret key using an environment variable named `SECRET_KEY`.

**macOS / Linux**
```bash
export SECRET_KEY="your-generated-secret-key"
```

**Windows PowerShell**
```powershell
$env:SECRET_KEY="your-generated-secret-key"
```

### Step 6️⃣ Run the Application

```bash
python app.py
```

### Step 7️⃣ Open in Your Browser

```text
http://127.0.0.1:5000
```

🎉 **Congratulations! Your Secure Login System is running.**

---

## 📸 Application Screenshots

Add your actual project screenshots here after running the application.

<div align="center">

### 🔐 Login Page
![Login Page](screenshots/login.png)

### 📝 Registration Page
![Registration Page](screenshots/register.png)

### 📊 User Dashboard
![Dashboard](screenshots/dashboard.png)

### 🚪 Logout Process
![Logout](screenshots/logout.png)

</div>

---

## 🧪 Security Testing Checklist

- [ ] Register a new user account.
- [ ] Verify password hashing in the database.
- [ ] Log in with valid credentials.
- [ ] Test incorrect passwords.
- [ ] Test input validation.
- [ ] Test SQL injection payloads in a local test environment.
- [ ] Verify CSRF protection.
- [ ] Test login rate limiting.
- [ ] Verify session management.
- [ ] Test logout functionality.

---

## 🚀 Future Enhancements

| Enhancement | Goal |
|---|---|
| 🔑 Two-Factor Authentication | Add an additional authentication layer. |
| 📧 Email Verification | Verify user email addresses. |
| 🔄 Password Reset | Enable secure password recovery. |
| 📊 Login Activity Monitoring | Track account login activity. |
| 🚨 Security Audit Logs | Record security-related events. |
| 🔒 Account Lockout | Add additional brute-force protection. |

---

## 🎓 Learning Outcomes

Through this project, I explored:

- Python Flask application development.
- Authentication and authorization concepts.
- Password hashing and verification.
- Database security.
- OWASP-related web security concepts.
- Secure session management.
- Common web application vulnerabilities.
- Secure coding practices.

---

## 👨‍💻 Developer

<div align="center">

### **VENKAT PRANAV RR**

🎓 Cyber Security Student | Aspiring Security Analyst

🔐 Passionate about Cybersecurity | Ethical Hacking | Web Application Security

[![GitHub](https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge&logo=github)](https://github.com/YOUR_USERNAME)

</div>

---

## ⚠️ Disclaimer

This project is developed strictly for **educational and cybersecurity learning purposes**.

It is not a production-ready authentication solution. Real-world deployment requires additional security hardening, HTTPS, secure configuration, thorough testing, and appropriate operational controls.

---

<div align="center">

![Footer](https://capsule-render.vercel.app/api?type=waving&color=0:0891b2,100:020617&height=120&section=footer)

### 🔐 SECURITY IS NOT AN OPTION. IT IS A NECESSITY.

**Built with 💙 Python | Powered by Security | Developed by VENKAT PRANAV RR**

⭐ If you find this project interesting, consider giving it a star!

</div>

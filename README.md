# 🚀 Smart Interview Preparation Tracker

A full-stack web application to track interview preparation progress, analyze performance, and provide smart insights like weak areas, streak tracking, and weekly reports.

---

## 📌 Features

### 👤 Authentication
- User Registration
- Login / Logout system
- Session-based authentication

### 📊 Progress Tracking
- Add daily practice data
- Track topics (DSA, DBMS, OS, etc.)
- Questions solved + time spent

### 🔥 Smart Analytics
- Streak tracking system
- Weekly performance report
- Improvement percentage calculation
- Weak topic detection

### 📈 Dashboard
- Interactive charts (Chart.js)
- Progress visualization
- Personalized suggestions

### 🌙 UI Features
- Dark mode toggle
- Responsive UI design
- Clean dashboard layout

---

## 🛠️ Tech Stack

**Frontend:**
- HTML5
- CSS3
- JavaScript
- Chart.js

**Backend:**
- Python Flask

**Database:**
- MySQL

---

## 📂 Project Structure
interview_tracker/
│
├── app.py
├── database.db (or MySQL DB)
│
├── templates/
│ ├── login.html
│ ├── register.html
│ ├── dashboard.html
│ ├── add.html
│
├── static/
│ ├── css/style.css
│ ├── js/script.js

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/interview-tracker.git
cd interview-tracker
2️⃣ Install dependencies
pip install flask mysql-connector-python

3️⃣ Setup MySQL Database

Create database:

CREATE DATABASE interview_tracker;

Create tables:

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(100)
);

CREATE TABLE progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    topic VARCHAR(100),
    date DATE,
    questions_solved INT,
    time_spent INT
);
4️⃣ Run the project
python app.py

Open browser:

http://127.0.0.1:5000
📊 Screenshots (add later)
Login Page
Dashboard
Progress Graph
💡 Future Improvements
AI-based topic recommendation
Resume scoring system
Export PDF report
Leaderboard system
Mobile responsive redesign
👨‍💻 Author

Bhargavi Mamidi

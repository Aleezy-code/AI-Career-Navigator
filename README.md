# 🚀 AI Career Navigator

AI Career Navigator ek modern AI-powered platform hai jo users ke resumes ko analyze karta hai, unki skills extract karta hai, aur unhe unki profile ke mutabiq best job matches aur career path suggest karta hai.

## ✨ Features
* **AI Resume Analysis:** PDF resumes se skills aur experience ka automatic extraction.
* **Smart Job Matching:** User ki skills aur current job market ke darmiyan matching score calculation.
* **Interactive Dashboard:** Visualization charts ke zariye apni proficiency check karein.
* **Secure Authentication:** Flask-JWT-Extended ke zariye secure login aur signup system.
* **Modern UI:** Glassmorphism design jo responsive aur user-friendly hai.

## 🛠️ Tech Stack
* **Backend:** Flask, Flask-SQLAlchemy (SQLite), Flask-JWT-Extended
* **Frontend:** HTML5, CSS3 (Glassmorphism), JavaScript (Fetch API)
* **AI/ML:** Scikit-learn (Cosine Similarity), SpaCy, PyPDF2
* **Visualization:** Chart.js

## 📂 Project Structure
```text
├── backend/
│   ├── database/          # DB initialization (db.py)
│   ├── models/            # Database Models (User, Job, Resume)
│   ├── routes/            # API Blueprints (Auth, Analysis, Jobs)
│   ├── ml/                # AI Logic (Extractor, Matcher)
│   ├── app.py             # Main Entry Point
│   └── requirements.txt   # Dependencies
├── frontend/
│   ├── static/css/        # Stylesheets
│   ├── static/js/         # Frontend Logic
│   ├── dashboard.html     # Main User View
│   ├── upload.html        # Resume Upload Page
│   └── ...
import os
from flask import Flask, render_template
from flask_jwt_extended import JWTManager
from flask_cors import CORS

# Project Configurations aur Database
from config import SQLALCHEMY_DATABASE_URI, JWT_SECRET_KEY
from database.db import db, init_db

# Models (DB Tables create karne ke liye zaroori hain)
from models.user_model import User
from models.resume_model import Resume
from models.job_model import Job

# Blueprints (Backend Routes)
from routes.auth import auth
from routes.resume import resume
from routes.jobs import jobs
from routes.analytics import analytics_bp

# -------------------------
# BASE PATH SETUP
# -------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    # Frontend files ka sahi rasta (Path)
    template_folder=os.path.join(BASE_DIR, "../frontend/templates"),
    static_folder=os.path.join(BASE_DIR, "../frontend/static")
)

# -------------------------
# CONFIGURATION
# -------------------------
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["JWT_SECRET_KEY"] = JWT_SECRET_KEY
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# -------------------------
# INITIALIZE EXTENSIONS
# -------------------------
init_db(app)      # Database setup
JWTManager(app)   # Token management
CORS(app)         # Frontend-Backend connection allow karne ke liye

# -------------------------
# REGISTER BLUEPRINTS (API Routes)
# -------------------------
# In prefixes ka matlab hai ke backend API calls "/auth/signup" ya "/api/analyze" honge
app.register_blueprint(auth, url_prefix='/auth')
app.register_blueprint(resume, url_prefix='/api')
app.register_blueprint(jobs, url_prefix='/api')
app.register_blueprint(analytics_bp, url_prefix='/analytics')

# -------------------------
# FRONTEND NAVIGATION ROUTES
# -------------------------
@app.route("/")
def home():
    # API status check karne ke liye
    return "AI Career Navigator API is running 🚀"

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/signup")
def signup_page():
    return render_template("signup.html")

@app.route("/dashboard")
def dashboard_page():
    # Ye route dashboard.html open karega
    return render_template("dashboard.html")

@app.route("/upload")
def upload_page():
    # Ye route upload.html open karega
    return render_template("upload.html")

@app.route("/result")
def result_page():
    # Resume analyze hone ke baad results dikhane ke liye
    return render_template("results.html")

# -------------------------
# RUN SERVER
# -------------------------
if __name__ == "__main__":
    # Debug mode on hai taake changes foran nazar aayein
    app.run(debug=True, port=5000)
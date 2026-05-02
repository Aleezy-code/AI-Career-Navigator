from flask import Blueprint, jsonify, request
from models.job_model import Job
from database.db import db
from ml.job_matcher import match_jobs

jobs = Blueprint("jobs", __name__)

# -------------------------
# JOB MATCHING API
# -------------------------
@jobs.route("/jobs/match", methods=["POST"])
def job_match():
    try:
        data = request.json
        if not data or "text" not in data:
            return jsonify({"error": "Resume text is required"}), 400

        resume_text = data["text"]

        # ML function call (Ye function jobs ki list return karega)
        matched_results = match_jobs(resume_text)

        return jsonify({
            "status": "success",
            "matched_jobs": matched_results
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------------------------
# RECOMMENDED JOBS (For Dashboard)
# -------------------------
@jobs.route("/jobs/sample", methods=["GET"])
def sample_jobs():
    """
    Dashboard ke liye jobs provide karta hai. 
    Pehle DB check karega, agar DB khali hai toh sample data bhejega.
    """
    try:
        # Database se latest 5 jobs nikalna
        db_jobs = Job.query.order_by(Job.posted_at.desc()).limit(5).all()
        
        if db_jobs:
            jobs_list = []
            for job in db_jobs:
                jobs_list.append({
                    "title": job.title,
                    "company": job.company,
                    "salary": job.salary,
                    "type": job.job_type,
                    "posted": job.posted_at.strftime("%d %b, %Y")
                })
            return jsonify({"jobs": jobs_list})
        
        # Fallback: Agar database mein jobs nahi hain toh ye dummy data dikhayega
        # Taake aapka dashboard "Loading..." par stuck na ho
        fallback_jobs = [
            {"title": "Senior UI/UX Designer", "company": "Amazon", "salary": "$250/hr", "type": "Full Time", "posted": "01 May, 2026"},
            {"title": "AI Content Strategist", "company": "Google", "salary": "$190/hr", "type": "Remote", "posted": "28 Apr, 2026"},
            {"title": "Backend Developer", "company": "Spotify", "salary": "$210/hr", "type": "Contract", "posted": "25 Apr, 2026"},
            {"title": "Python Developer", "company": "Netflix", "salary": "$180/hr", "type": "Full Time", "posted": "20 Apr, 2026"}
        ]
        
        return jsonify({"jobs": fallback_jobs})

    except Exception as e:
        return jsonify({"error": "Could not fetch jobs"}), 500
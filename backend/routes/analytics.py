from flask import Blueprint, jsonify, request
from models.resume_model import Resume
from database.db import db
# Agar aap JWT use kar rahe hain toh ye zaroori hai
# from flask_jwt_extended import jwt_required, get_jwt_identity 

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/api/user-stats', methods=['GET'])
# @jwt_required() # User login hona chahiye
def get_user_stats():
    # Farz karein user_id abhi 1 hai (Jab login system set ho jaye toh get_jwt_identity() use karein)
    user_id = 1 
    
    # Database se latest resume ka data nikalna
    resume_data = Resume.query.filter_by(user_id=user_id).order_id(Resume.uploaded_at.desc()).first()
    
    if not resume_data:
        return jsonify({
            "error": "No resume found",
            "skills": [],
            "levels": [],
            "suggestions": "Please upload your resume to see AI analysis."
        }), 404

    # Frontend Chart.js aur Suggestions ke liye data bhejrahe hain
    return jsonify({
        "status": "success",
        "skills": resume_data.skills,           # Example: ["Python", "React", "SQL"]
        "levels": resume_data.skill_levels,    # Example: [85, 70, 90]
        "suggestions": resume_data.ai_suggestions,
        "last_updated": resume_data.uploaded_at.strftime("%d %b, %Y")
    })

@analytics_bp.route('/api/dashboard-summary', methods=['GET'])
def get_summary():
    # Dashboard ke top widgets ke liye random stats ya real count
    return jsonify({
        "total_matches": 386,
        "profile_strength": "85%",
        "new_recommendations": 12
    })
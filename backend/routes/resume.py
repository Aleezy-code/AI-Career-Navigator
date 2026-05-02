import os
import traceback
from flask import Blueprint, request, jsonify
from utils.pdf_parser import extract_text, validate_pdf
from ml.skill_extractor import extract_skills
from ml.job_matcher import match_jobs
from ml.ai_suggestions import get_suggestions
from utils.chart import create_chart
from models.resume_model import Resume
from database.db import db
from flask_jwt_extended import jwt_required, get_jwt_identity

# Blueprint definition
resume = Blueprint("resume", __name__)

@resume.route("/analyze", methods=["POST"])
@jwt_required()
def analyze():
    try:
        # 1. User identification
        current_user_id = get_jwt_identity()
        print(f"\n--- 🚀 STARTING ANALYSIS FOR USER: {current_user_id} ---")

        # 2. File retrieval and validation
        if 'file' not in request.files:
            print("DEBUG ERROR: 'file' key missing in request.files")
            return jsonify({"error": "No file part in the request"}), 400
            
        file = request.files.get("file")

        if not file or file.filename == '':
            print("DEBUG ERROR: No file selected by user")
            return jsonify({"error": "No selected file"}), 400
        
        if not validate_pdf(file):
            print(f"DEBUG ERROR: Invalid file format ({file.filename})")
            return jsonify({"error": "Invalid file format. Only PDF is allowed."}), 400

        # 3. Folder Check (Auto-create charts directory if missing)
        charts_dir = os.path.join(os.getcwd(), "frontend/static/charts")
        if not os.path.exists(charts_dir):
            os.makedirs(charts_dir, exist_ok=True)
            print(f"DEBUG: Created missing directory: {charts_dir}")

        # 4. Text Extraction Test
        print("DEBUG: Step 1 - Extracting text from PDF...")
        text = extract_text(file)
        if not text or len(text.strip()) == 0:
            print("DEBUG ERROR: extract_text returned None or Empty text")
            return jsonify({"error": "Could not read PDF. Ensure it is not a scanned image."}), 400
        print(f"DEBUG: Text extracted successfully ({len(text)} characters)")

        # 5. ML extraction Test
        print("DEBUG: Step 2 - Extracting skills using ML...")
        skills = extract_skills(text)
        print(f"DEBUG: Skills found: {skills}")
        
        # Skill levels (Dynamic based on count)
        levels = [85, 75, 90, 70, 80, 65, 88][:len(skills)] 

        # 6. Chart Creation Test (With Fallback)
        print("DEBUG: Step 3 - Generating Visualization Chart...")
        try:
            chart_filename = create_chart(current_user_id, skills, levels)
            print(f"DEBUG: Chart saved as: {chart_filename}")
        except Exception as chart_err:
            print(f"⚠️ DEBUG WARNING (Chart): {str(chart_err)}")
            chart_filename = "default_chart.png" # Pura process na ruke isliye fallback

        # 7. Database Save Test
        print("DEBUG: Step 4 - Saving results to Database...")
        try:
            new_resume = Resume(
                user_id=current_user_id,
                filename=file.filename,
                skills=skills,
                skill_levels=levels,
                ai_suggestions=get_suggestions(text),
                matched_jobs_summary=match_jobs(text)
            )
            db.session.add(new_resume)
            db.session.commit()
            print("DEBUG: Database commit successful ✅")
        except Exception as db_err:
            db.session.rollback()
            print(f"DEBUG ERROR (Database): {str(db_err)}")
            raise db_err

        # 8. Final Response
        print(f"--- ✅ ANALYSIS COMPLETE FOR USER {current_user_id} ---\n")
        return jsonify({
            "status": "success",
            "message": "Resume analyzed successfully",
            "data": {
                "skills": skills,
                "levels": levels,
                "jobs": match_jobs(text),
                "suggestions": get_suggestions(text),
                "chart_url": f"/static/charts/{chart_filename}"
            }
        }), 200

    except Exception as e:
        db.session.rollback()
        print("\n!!! 🛑 CRITICAL BACKEND ERROR 🛑 !!!")
        print(traceback.format_exc())
        print("----------------------------------------\n")
        return jsonify({
            "error": "Analysis failed", 
            "details": str(e)
        }), 500
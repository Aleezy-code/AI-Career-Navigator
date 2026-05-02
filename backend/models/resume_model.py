from database.db import db
from datetime import datetime

class Resume(db.Model):
    __tablename__ = 'resumes'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Filename aur path
    filename = db.Column(db.String(100), nullable=False)
    
    # AI Extracted Data
    # Skills: ["Python", "React", "SQL"]
    # Skill Levels: [80, 70, 90]
    skills = db.Column(db.JSON, nullable=True) 
    skill_levels = db.Column(db.JSON, nullable=True) 
    
    # AI Suggestions text (Detailed feedback)
    ai_suggestions = db.Column(db.Text, nullable=True)
    
    # Matching Jobs ka summary stored as JSON list
    matched_jobs_summary = db.Column(db.JSON, nullable=True)

    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """
        Dashboard API ke liye resume data ko dictionary mein convert karta hai.
        """
        return {
            "id": self.id,
            "user_id": self.user_id,
            "filename": self.filename,
            "skills": self.skills or [],
            "skill_levels": self.skill_levels or [],
            "suggestions": self.ai_suggestions or "No suggestions available.",
            "matched_jobs": self.matched_jobs_summary or [],
            "date": self.uploaded_at.strftime("%d %b, %Y")
        }

    def __repr__(self):
        return f'<Resume {self.filename} for User ID {self.user_id}>'
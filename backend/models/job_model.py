from database.db import db
from datetime import datetime

class Job(db.Model):
    __tablename__ = 'jobs'

    id = db.Column(db.Integer, primary_key=True)
    
    # Job ki basic details
    title = db.Column(db.String(100), nullable=False) # e.g., Senior UI/UX Designer
    company = db.Column(db.String(100), nullable=False) # e.g., Amazon
    location = db.Column(db.String(100), default="Remote")
    
    # Salary aur Timing
    salary = db.Column(db.String(50), nullable=True) # e.g., $250/hr
    job_type = db.Column(db.String(50), default="Full-time") # Full-time, Part-time, Remote
    
    # Matching ke liye zaroori details
    description = db.Column(db.Text, nullable=True)
    required_skills = db.Column(db.JSON, nullable=True) # e.g., ["Python", "React"]
    
    # External link
    apply_link = db.Column(db.String(255), nullable=True)
    
    posted_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """
        Ye method database object ko direct dictionary (JSON) mein convert kar dega.
        Dashboard API ke liye ye bohat kaam aayega.
        """
        return {
            "id": self.id,
            "title": self.title,
            "company": self.company,
            "location": self.location,
            "salary": self.salary,
            "job_type": self.job_type,
            "skills": self.required_skills,
            "apply_link": self.apply_link,
            "posted_at": self.posted_at.strftime("%d %b, %Y")
        }

    def __repr__(self):
        return f'<Job {self.title} at {self.company}>'
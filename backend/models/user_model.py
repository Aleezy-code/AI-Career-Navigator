from database.db import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False) # Hashed password store hoga
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship: Ek user ke multiple resumes ho sakte hain
    # 'backref' se hum resume.owner likh kar user ka data nikal sakte hain
    resumes = db.relationship('Resume', backref='owner', lazy=True)

    def to_dict(self):
        """
        User ki basic info JSON format mein dene ke liye.
        Security check: Password kabhi bhi yahan add nahi karna.
        """
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "joined_on": self.created_at.strftime("%d %b, %Y")
        }

    def __repr__(self):
        return f'<User {self.username}>'
from flask_sqlalchemy import SQLAlchemy

# Database instance initialize karna
db = SQLAlchemy()

def init_db(app):
    """
    App ke saath database ko link karne aur tables create karne ke liye.
    """
    db.init_app(app)
    
    # Ye block ensure karta hai ke models database mein tables ban jayein
    with app.app_context():
        # Models ko yahan import karna zaroori hai taake SQLAlchemy unhe pehchaan sake
        from models.user_model import User
        from models.resume_model import Resume
        from models.job_model import Job
        
        db.create_all()
        print("Database tables created successfully! 🚀")
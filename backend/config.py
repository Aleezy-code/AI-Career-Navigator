import os

# Base Directory setup (Files kahan save hongi uske liye)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# -------------------------
# DATABASE CONFIG
# -------------------------
# Ye aapki db.sqlite3 file ko backend folder ke andar hi rakhega
SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "db.sqlite3")
SQLALCHEMY_TRACK_MODIFICATIONS = False # Memory bachane ke liye isse False rakhte hain

# -------------------------
# SECURITY KEYS
# -------------------------
SECRET_KEY = "super-secret-key-change-this-later"
JWT_SECRET_KEY = "jwt-secret-key-for-career-navigator"

# -------------------------
# UPLOAD CONFIG (Resume analysis ke liye zaroori)
# -------------------------
# Isse pata chalega ke resume ki PDFs kahan save karni hain
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static/uploads")
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # File size limit 16MB

# Ye line check karegi ke agar folder nahi hai toh bana dega
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
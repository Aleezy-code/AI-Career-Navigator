import re

# Extended Skills Database (Aap ismein aur bhi add kar sakte hain)
SKILLS_DB = [
    # Programming Languages
    "python", "javascript", "java", "c++", "ruby", "php", "swift", "golang", "typescript",
    
    # Web Technologies
    "react", "angular", "vue", "flask", "django", "nodejs", "html", "css", "bootstrap", "tailwind",
    
    # Data Science & AI
    "machine learning", "deep learning", "nlp", "data analysis", "pandas", "numpy", "scikit-learn", 
    "tensorflow", "pytorch", "tableau", "power bi",
    
    # Database & Tools
    "sql", "mysql", "postgresql", "mongodb", "firebase", "aws", "docker", "kubernetes", "git", "github",
    
    # Design & Others
    "ui", "ux", "figma", "adobe xd", "photoshop", "canva", "product management", "agile"
]

def extract_skills(text):
    """
    Resume text se skills extract karta hai using Regex matching.
    """
    if not text:
        return []

    text = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        # Regex ka use kiya hai taake 'java' search karte waqt 'javascript' match na ho jaye
        # \b word boundaries check karta hai
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.append(skill.title()) # Capitalize karke save karega (e.g., Python)

    # Duplicate hatane ke liye set use kiya
    return list(set(found_skills))

def get_skill_levels(skills):
    """
    Dashboard chart ke liye random proficiency levels generate karta hai.
    (In real world, ye AI ya test score se aata hai)
    """
    import random
    return [random.randint(60, 95) for _ in skills]
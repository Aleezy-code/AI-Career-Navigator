import re

def get_suggestions(text):
    """
    Resume text ko analyze karke personalized career suggestions deta hai.
    """
    if not text or len(text) < 50:
        return "Your resume seems a bit short. Try adding more details about your projects and responsibilities."

    suggestions = []
    text = text.lower()

    # 1. Formatting & Impact Suggestions
    if not re.search(r"project|accomplished|developed|managed", text):
        suggestions.append("Use more 'action verbs' like Developed, Managed, or Optimized to show impact.")
    
    if not re.search(r"\d+%", text) and not re.search(r"\$\d+", text):
        suggestions.append("Try to quantify your achievements (e.g., 'Improved efficiency by 20%') to impress recruiters.")

    # 2. Tech-Specific Suggestions
    if "python" in text and "flask" not in text and "django" not in text:
        suggestions.append("Since you know Python, consider learning a web framework like Flask or Django to broaden your backend skills.")
    
    if "ui" in text or "ux" in text:
        if "figma" not in text and "adobe" not in text:
            suggestions.append("For a UI/UX profile, adding proficiency in tools like Figma or Adobe XD is highly recommended.")

    # 3. General Profile Strength
    if "certification" not in text and "certified" not in text:
        suggestions.append("Adding industry certifications (like AWS, Google, or Coursera) can boost your profile's credibility.")

    # 4. Final Output Construction
    if not suggestions:
        return (
            "Your resume looks solid! Focus on networking on LinkedIn and tailoring your "
            "summary for each specific job role you apply for."
        )

    # Combine top 3 suggestions for a clean look
    return " ".join(suggestions[:3])
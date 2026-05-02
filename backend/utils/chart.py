import matplotlib.pyplot as plt
import os

def create_chart(user_id, skills, levels):
    """
    User ke skills aur levels ke mutabiq professional chart banata hai.
    """
    if not skills or not levels:
        return None

    # Chart ki styling (Modern Look)
    plt.style.use('ggplot') # Clean background
    plt.figure(figsize=(8, 5))
    
    # Purple color bars taake aapke Blue-Purple theme se match kare
    bars = plt.bar(skills, levels, color='#8b5cf6', border_radius=5 if hasattr(plt.bar, 'border_radius') else 0)
    
    # Chart titles aur labels
    plt.title(f'Skill Mastery Analysis', fontsize=14, pad=15, color='#1e293b')
    plt.xlabel('Skills', fontsize=12, color='#64748b')
    plt.ylabel('Proficiency (%)', fontsize=12, color='#64748b')
    plt.ylim(0, 100) # Percentage hamesha 0-100 honi chahiye

    # Path setup: Har user ke liye unique image
    # Note: Frontend templates ke hisab se path set kiya hai
    static_dir = os.path.join(os.path.dirname(__file__), "../../frontend/static/charts")
    os.makedirs(static_dir, exist_ok=True)
    
    filename = f"chart_{user_id}.png"
    save_path = os.path.join(static_dir, filename)

    # Save and close
    plt.tight_layout()
    plt.savefig(save_path, transparent=True) # Transparent background for glass effect
    plt.close()
    
    return filename # Sirf filename return karein taake DB mein save ho sake
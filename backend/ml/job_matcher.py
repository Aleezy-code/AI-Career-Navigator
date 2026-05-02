from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from models.job_model import Job

def match_jobs(resume_text):
    """
    User ke resume text ko database mein maujood saari jobs se compare karta hai.
    """
    try:
        # 1. Database se saari jobs fetch karna
        db_jobs = Job.query.all()
        
        if not db_jobs:
            # Agar DB khali hai toh empty list return karein
            return []

        # 2. Jobs ka text prepare karna (Title + Description + Skills)
        job_descriptions = []
        for job in db_jobs:
            # Hum saari details ko ek string mein mix kar dete hain better matching ke liye
            combined_info = f"{job.title} {job.description} {' '.join(job.required_skills if job.required_skills else [])}"
            job_descriptions.append(combined_info.lower())

        # 3. TF-IDF Vectorization
        vec = TfidfVectorizer(stop_words='english')
        # Resume aur saari jobs ko ek saath vectorize karna
        all_texts = [resume_text.lower()] + job_descriptions
        vectors = vec.fit_transform(all_texts)

        # 4. Cosine Similarity (Resume vs All Jobs)
        # vectors[0:1] resume hai, vectors[1:] baaki saari jobs hain
        sim_scores = cosine_similarity(vectors[0:1], vectors[1:])[0]

        # 5. Results ko format karna
        results = []
        for i, score in enumerate(sim_scores):
            # Hum sirf wahi jobs dikhayenge jo kam az kam 10% match hon
            if score > 0.10: 
                results.append({
                    "id": db_jobs[i].id,
                    "title": db_jobs[i].title,
                    "company": db_jobs[i].company,
                    "score": int(round(score * 100)), # Score ko percentage mein convert kar diya (e.g. 85)
                    "salary": db_jobs[i].salary,
                    "link": db_jobs[i].apply_link
                })

        # Score ke hisab se sort karna (Highest match pehle)
        results = sorted(results, key=lambda x: x['score'], reverse=True)

        return results[:5] # Top 5 matches return karna

    except Exception as e:
        print(f"Error in job matching: {e}")
        return []
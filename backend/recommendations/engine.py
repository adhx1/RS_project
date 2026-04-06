import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from jobs.models import Job
from users.models import Profile

class RecommendationEngine:
    def __init__(self, user_profile: Profile):
        self.user_profile = user_profile

    def get_recommendations(self, top_n=5):
        # 1. Fetch all jobs
        jobs = Job.objects.all()
        if not jobs.exists():
            return []

        # 2. DataFrame for analysis
        jobs_df = pd.DataFrame(list(jobs.values()))
        
        # 3. Content-Based Filtering (Skills)
        # Combine user skills and jobs' required skills
        all_skills = jobs_df['skills_required'].tolist()
        user_skills = self.user_profile.skills
        
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(all_skills + [user_skills])
        
        # Last row is user's skills
        cosine_sim = cosine_similarity(tfidf_matrix[-1:], tfidf_matrix[:-1])
        skill_scores = cosine_sim[0]

        # 4. Contextual Scoring
        final_scores = []
        for i, row in jobs_df.iterrows():
            # Skill Match (70%)
            score = skill_scores[i] * 0.70
            
            # Location Match (10%)
            if self.user_profile.location.lower() == row['location'].lower():
                score += 0.10
                
            # Experience Match (10%)
            # (Simplistic: if user has >= experience required)
            if self.user_profile.experience >= row['experience']:
                score += 0.10
                
            # Salary Match (10%)
            # (Simplistic: if job salary >= user's expected salary)
            if row['salary'] >= self.user_profile.expected_salary:
                score += 0.10
                
            final_scores.append({
                'id': row['id'],
                'title': row['title'],
                'skills_required': row['skills_required'],
                'location': row['location'],
                'experience': row['experience'],
                'salary': row['salary'],
                'match_percentage': round(score * 100, 2)
            })

        # 5. Rank and return top N
        ranked_jobs = sorted(final_scores, key=lambda x: x['match_percentage'], reverse=True)
        return ranked_jobs[:top_n]

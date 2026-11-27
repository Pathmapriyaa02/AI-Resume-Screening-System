
def recommend_jobs(skills):

    job_roles = {
        "Python Developer": [
            "Python", "SQL", "Flask", "OOP", "Git"
        ],

        "Java Developer": [
            "Java", "SQL", "OOP", "DBMS", "Git"
        ],

        "Data Analyst": [
            "Python", "SQL", "Power BI", "Excel", "Data Analysis"
        ],

        "AI/ML Engineer": [
            "Python", "Machine Learning", "Deep Learning",
            "NLP", "SQL", "Scikit-learn"
        ],

        "Web Developer": [
            "HTML", "CSS", "JavaScript", "Flask", "SQL"
        ],

        "Database Developer": [
            "SQL", "MySQL", "DBMS", "Python"
        ],

        "Power BI Developer": [
            "Power BI", "SQL", "Excel", "Data Analysis", "DAX"
        ]
    }

    recommendations = []

    user_skills = [skill.lower() for skill in skills]

    for role, required_skills in job_roles.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in user_skills
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in user_skills
        ]

        score = (len(matched) / len(required_skills)) * 100

        recommendations.append({
            "role": role,
            "score": round(score, 2),
            "matched_skills": matched,
            "missing_skills": missing
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations

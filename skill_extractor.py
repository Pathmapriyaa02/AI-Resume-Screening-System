
import re

def extract_skills(text):

    skills_list = [
    "Python",
    "Java",
    "SQL",
    "MySQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Power BI",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Flask",
    "Excel",
    "Git",
    "GitHub",
    "Data Analysis",
    "OOP",
    "DBMS",
    "Scikit-learn",
    "DAX"
]
    found_skills = []

    for skill in skills_list:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills

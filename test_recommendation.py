
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from job_recommender import recommend_jobs

# Extract resume text
resume_text = extract_resume_text("Pathmapriyaa.pdf")

# Extract skills
skills = extract_skills(resume_text)

# Recommend suitable jobs
recommendations = recommend_jobs(skills)

print("\n========== JOB RECOMMENDATIONS ==========\n")

for job in recommendations:
    print("Job Role:", job["role"])
    print("Match Score:", job["score"], "%")
    print("Matched Skills:", ", ".join(job["matched_skills"]))
    print("--------------------------------")

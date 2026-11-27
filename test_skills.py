
from resume_parser import extract_resume_text
from skill_extractor import extract_skills

# Read the resume
resume_text = extract_resume_text("Pathmapriyaa.pdf")

# Identify skills
skills = extract_skills(resume_text)

print("\n========== SKILLS DETECTED ==========\n")

for skill in skills:
    print("✔", skill)

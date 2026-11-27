
from resume_parser import extract_resume_text
from job_matcher import calculate_match

# Read your resume
resume_text = extract_resume_text("Pathmapriyaa.pdf")

# Sample AI/ML Engineer job description
job_description = """
We are looking for an AI/ML Engineer.

Required skills:
Python, Java, SQL, Machine Learning,
Deep Learning, NLP, Data Analysis,
Flask, Power BI and problem solving.

Responsibilities:
Develop machine learning models,
work with data, build AI applications,
and analyze information.
"""

# Calculate matching percentage
match = calculate_match(resume_text, job_description)

print("\n========== JOB MATCHING RESULT ==========")
print("Job Role: AI/ML Engineer")
print("Resume Match:", match, "%")

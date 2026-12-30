from jd_parser import extract_jd_text
from skill_extractor import extract_skills

# Load job description
jd_path = "data/data/job_descriptions/sample_jd.txt"

jd_text = extract_jd_text(jd_path)

# Extract required skills
jd_skills = extract_skills(jd_text)

print("\n===== JOB DESCRIPTION SKILLS =====")

for skill in jd_skills:
    print("-", skill)

print("\nTotal JD Skills Found:", len(jd_skills))
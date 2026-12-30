from pdf_parser import extract_text
from skill_extractor import extract_skills

# Resume PDF path
resume_path = "data/data/resume/sample_resume.pdf"

# Extract text from resume
resume_text = extract_text(resume_path)

# Extract skills
resume_skills = extract_skills(resume_text)

print("\n===== RESUME SKILLS =====")

for skill in resume_skills:
    print("-", skill)

print("\nTotal Resume Skills Found:", len(resume_skills))
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from compare_skills import compare_skills_detailed

resume_skills = [
    "Python",
    "Neural Networks",
    "SQL",
    "Pandas"
]

jd_skills = [
    "Python",
    "Deep Learning",
    "SQL",
    "AWS"
]

matched, missing, percentage, details = compare_skills_detailed(
    resume_skills,
    jd_skills
)

print("\nMATCHED SKILLS:", matched)
print("MISSING SKILLS:", missing)
print("MATCH PERCENTAGE:", percentage)

print("\nDETAILED MATCHING:")

for item in details:
    print("\nJob Skill:", item["jd_skill"])
    print("Resume Skill:", item["resume_skill"])
    print("Method:", item["method"])
    print("Similarity:", item["similarity"])
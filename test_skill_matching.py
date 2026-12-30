import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from compare_skills import compare_skills

test_cases = [
    {
        "name": "Test 1: Exact Matching",
        "resume": ["Python", "SQL", "Machine Learning"],
        "jd": ["Python", "SQL", "Machine Learning"]
    },
    {
        "name": "Test 2: Different Skill Names",
        "resume": ["Deep Learning", "Neural Networks"],
        "jd": ["Neural Networks", "Deep Learning"]
    },
    {
        "name": "Test 3: Unrelated Skills",
        "resume": ["Java", "HTML", "CSS"],
        "jd": ["AWS", "Docker", "TensorFlow"]
    },
    {
        "name": "Test 4: Alias Matching",
        "resume": ["ML", "NLP", "sklearn"],
        "jd": ["Machine Learning", "Natural Language Processing", "Scikit-learn"]
    }
]

for test in test_cases:
    print("\n" + "=" * 45)
    print(test["name"])
    print("=" * 45)

    matched, missing, percentage = compare_skills(
        test["resume"],
        test["jd"]
    )

    print("Resume Skills:", test["resume"])
    print("Job Skills:", test["jd"])
    print("Matched Skills:", matched)
    print("Missing Skills:", missing)
    print("Match Percentage:", percentage)
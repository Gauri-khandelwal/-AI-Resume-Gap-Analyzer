import re


# ==========================================
# ATS RESUME CHECKER
# ==========================================

def check_resume_ats(resume_text):

    if not resume_text or not resume_text.strip():
        return {
            "score": 0,
            "checks": {},
            "suggestions": ["Please provide readable resume text."]
        }

    text = resume_text.lower()

    checks = {}

    # 1. CONTACT INFORMATION

    email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    phone_pattern = r'(\+?\d[\d\s\-\(\)]{8,}\d)'

    checks["Email Address"] = bool(
        re.search(email_pattern, resume_text)
    )

    checks["Phone Number"] = bool(
        re.search(phone_pattern, resume_text)
    )

    # 2. EDUCATION SECTION

    education_keywords = [
        "education",
        "academic",
        "qualification",
        "degree",
        "university",
        "college"
    ]

    checks["Education Section"] = any(
        word in text for word in education_keywords
    )

    # 3. SKILLS SECTION

    skills_keywords = [
        "skills",
        "technical skills",
        "programming skills",
        "technologies"
    ]

    checks["Skills Section"] = any(
        word in text for word in skills_keywords
    )

    # 4. EXPERIENCE SECTION

    experience_keywords = [
        "experience",
        "internship",
        "work history",
        "professional experience",
        "employment"
    ]

    checks["Experience Section"] = any(
        word in text for word in experience_keywords
    )

    # 5. PROJECT SECTION

    project_keywords = [
        "projects",
        "academic projects",
        "personal projects",
        "project experience"
    ]

    checks["Projects Section"] = any(
        word in text for word in project_keywords
    )

    # 6. SUMMARY SECTION

    summary_keywords = [
        "summary",
        "profile",
        "objective",
        "career objective",
        "professional summary"
    ]

    checks["Professional Summary"] = any(
        word in text for word in summary_keywords
    )

    # 7. CERTIFICATIONS SECTION

    certification_keywords = [
        "certification",
        "certifications",
        "courses",
        "certificates"
    ]

    checks["Certifications Section"] = any(
        word in text for word in certification_keywords
    )

    # 8. ACTION VERBS

    action_verbs = [
        "developed",
        "implemented",
        "created",
        "designed",
        "built",
        "managed",
        "analyzed",
        "improved",
        "achieved",
        "trained",
        "performed",
        "automated"
    ]

    checks["Action Verbs"] = any(
        re.search(r"\b" + verb + r"\b", text)
        for verb in action_verbs
    )

    # 9. QUANTIFIABLE ACHIEVEMENTS

    checks["Quantifiable Achievements"] = bool(
        re.search(r"\b\d+(\.\d+)?%?\b", text)
    )

    # 10. RESUME LENGTH

    word_count = len(resume_text.split())

    checks["Appropriate Resume Length"] = (
        150 <= word_count <= 1000
    )

    # ==========================================
    # SCORE CALCULATION
    # ==========================================

    total_checks = len(checks)

    passed_checks = sum(checks.values())

    score = round(
        (passed_checks / total_checks) * 100,
        2
    )

    # ==========================================
    # SUGGESTIONS
    # ==========================================

    suggestions = []

    suggestion_map = {
        "Email Address": "Add a professional email address.",
        "Phone Number": "Add a valid contact number.",
        "Education Section": "Include your education and qualifications.",
        "Skills Section": "Add a clearly labelled technical skills section.",
        "Experience Section": "Include internship or work experience, if applicable.",
        "Projects Section": "Add relevant academic or personal projects.",
        "Professional Summary": "Add a short professional summary.",
        "Certifications Section": "Include relevant certifications.",
        "Action Verbs": "Use strong action verbs such as Developed, Implemented, and Designed.",
        "Quantifiable Achievements": "Add measurable results where accurate, such as percentages or project metrics.",
        "Appropriate Resume Length": "Review resume length and remove unnecessary information."
    }

    for check, passed in checks.items():

        if not passed:
            suggestions.append(suggestion_map[check])

    return {
        "score": score,
        "checks": checks,
        "suggestions": suggestions,
        "word_count": word_count,
        "passed_checks": passed_checks,
        "total_checks": total_checks
    }


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    sample_resume = """
    Gauri Khandelwal
    Email: example@gmail.com
    Phone: 9876543210

    Professional Summary
    Artificial Intelligence and Machine Learning student.

    Education
    B.E. Artificial Intelligence and Machine Learning.

    Skills
    Python, Machine Learning, SQL, Pandas.

    Experience
    AI/ML Intern.

    Projects
    Developed a Resume Analyzer using Python.

    Certifications
    IBM AI Fundamentals.
    """

    result = check_resume_ats(sample_resume)

    print("\n========== ATS RESUME CHECKER ==========")

    print("ATS Readiness Score:", result["score"], "%")

    print("\nChecklist:")

    for check, passed in result["checks"].items():

        status = "PASS" if passed else "NEEDS IMPROVEMENT"

        print(check, ":", status)

    print("\nSuggestions:")

    for suggestion in result["suggestions"]:
        print("-", suggestion)

    print("\n========================================")
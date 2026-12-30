import re

# ==========================================
# 1. SKILL DATABASE
# ==========================================

SKILLS = [
    "Python",
    "Java",
    "C++",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Statistics",
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "SQL",
    "MySQL",
    "MongoDB",
    "TensorFlow",
    "PyTorch",
    "Keras",
    "Data Science",
    "Data Preprocessing",
    "Data Cleaning",
    "Exploratory Data Analysis",
    "Feature Engineering",
    "Model Evaluation",
    "Classification",
    "Regression",
    "Clustering",
    "Neural Networks",
    "CNN",
    "RNN",
    "LSTM",
    "NLP",
    "Natural Language Processing",
    "Computer Vision",
    "Generative AI",
    "LLM",
    "Prompt Engineering",
    "Git",
    "GitHub",
    "Docker",
    "REST API",
    "REST APIs",
    "FastAPI",
    "Flask",
    "Streamlit",
    "Cloud Computing",
    "AWS",
    "Azure",
    "Google Cloud",
    "Data Structures",
    "Algorithms",
    "OOP",
    "Operating Systems",
    "DBMS",
    "HTML",
    "CSS",
    "JavaScript",
    "Power BI",
    "Tableau",
    "Excel"
]


# ==========================================
# 2. SKILL ALIASES
# ==========================================

SKILL_ALIASES = {
    "ml": "Machine Learning",
    "machine-learning": "Machine Learning",
    "dl": "Deep Learning",
    "deep-learning": "Deep Learning",
    "ai": "Artificial Intelligence",
    "artificial-intelligence": "Artificial Intelligence",
    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "tf": "TensorFlow",
    "nlp": "Natural Language Processing",
    "natural-language-processing": "Natural Language Processing",
    "cv": "Computer Vision",
    "llms": "LLM",
    "large language model": "LLM",
    "large language models": "LLM",
    "eda": "Exploratory Data Analysis",
    "rest apis": "REST API",
    "restful api": "REST API",
    "restful apis": "REST API",
    "oops": "OOP",
    "ds": "Data Science",
    "amazon web services": "AWS",
    "amazon cloud": "AWS",
    "microsoft azure": "Azure",
    "google cloud platform": "Google Cloud",
    "gcp": "Google Cloud",
    "github": "GitHub",
    "restful web services": "REST API"
}


# ==========================================
# 3. NORMALIZE SKILL NAME
# ==========================================

def normalize_skill_name(skill):

    normalized = " ".join(
        skill.lower().strip().split()
    )

    return SKILL_ALIASES.get(
        normalized,
        skill.strip()
    )


# ==========================================
# 4. EXTRACT SKILLS
# ==========================================

def extract_skills(text):

    if not text or not isinstance(text, str):
        return []

    found_skills = set()

    text_lower = text.lower()

    # Search standard skill names
    for skill in SKILLS:

        pattern = (
            r"(?<!\w)"
            + re.escape(skill.lower())
            + r"(?!\w)"
        )

        if re.search(pattern, text_lower):

            canonical_skill = normalize_skill_name(skill)

            found_skills.add(canonical_skill)

    # Search skill aliases
    for alias, standard_name in SKILL_ALIASES.items():

        pattern = (
            r"(?<!\w)"
            + re.escape(alias)
            + r"(?!\w)"
        )

        if re.search(pattern, text_lower):

            found_skills.add(standard_name)

    return sorted(
        found_skills,
        key=str.lower
    )


# ==========================================
# 5. TEST SKILL EXTRACTION
# ==========================================

if __name__ == "__main__":

    sample_text = """
    I have knowledge of Python, ML, AI, NLP,
    Pandas, NumPy, Scikit-learn, SQL,
    TensorFlow, Deep Learning, GitHub,
    Streamlit, AWS and Docker.
    """

    extracted = extract_skills(sample_text)

    print("\n========== SKILL EXTRACTION ==========")

    for skill in extracted:
        print("-", skill)

    print("\nTotal Skills Found:", len(extracted))

    print("=====================================")
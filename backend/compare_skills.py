from pypdf import PdfReader
from sklearn.metrics.pairwise import cosine_similarity

from skill_extractor import extract_skills
from recommendations import recommend_skills
from retriever import load_embedding_model


# ==========================================
# 1. SKILL SYNONYMS
# ==========================================

SKILL_SYNONYMS = {
    "ml": "machine learning",
    "machine-learning": "machine learning",

    "dl": "deep learning",
    "deep-learning": "deep learning",

    "nlp": "natural language processing",
    "natural-language-processing": "natural language processing",

    "sklearn": "scikit-learn",
    "scikit learn": "scikit-learn",

    "tf": "tensorflow",

    "git hub": "github",

    "eda": "exploratory data analysis",
    "exploratory-data-analysis": "exploratory data analysis",

    "restful api": "rest api",
    "restful web services": "rest api",

    "aws cloud": "aws",
    "amazon web services": "aws",

    "gcp": "google cloud",
    "google cloud platform": "google cloud",
}


# ==========================================
# 2. NORMALIZE SKILL NAMES
# ==========================================

def normalize_skill(skill):

    normalized = " ".join(
        skill.lower().strip().split()
    )

    return SKILL_SYNONYMS.get(
        normalized,
        normalized
    )


# ==========================================
# 3. SEMANTIC SKILL MATCHING
# ==========================================

def semantic_skill_match(
    resume_skills,
    jd_skills,
    threshold=0.72
):

    if not resume_skills or not jd_skills:
        return {}

    # Load cached embedding model
    model = load_embedding_model()

    resume_list = list(resume_skills)
    jd_list = list(jd_skills)

    # Generate resume embeddings
    resume_embeddings = model.encode(
        resume_list,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Generate job description embeddings
    jd_embeddings = model.encode(
        jd_list,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Calculate cosine similarity
    similarity_matrix = cosine_similarity(
        jd_embeddings,
        resume_embeddings
    )

    semantic_matches = {}

    used_resume_indices = set()
    used_jd_indices = set()

    possible_matches = []

    # Find possible matches
    for i, jd_skill in enumerate(jd_list):

        for j, resume_skill in enumerate(resume_list):

            score = float(similarity_matrix[i][j])

            if score >= threshold:

                possible_matches.append(
                    (score, i, j)
                )

    # Select highest similarity first
    possible_matches.sort(
        reverse=True
    )

    for score, i, j in possible_matches:

        if i in used_jd_indices:
            continue

        if j in used_resume_indices:
            continue

        semantic_matches[jd_list[i]] = {
            "resume_skill": resume_list[j],
            "similarity": round(score, 4)
        }

        used_jd_indices.add(i)
        used_resume_indices.add(j)

    return semantic_matches


# ==========================================
# 4. READ RESUME PDF
# ==========================================

def read_resume(pdf_path):

    reader = PdfReader(pdf_path)

    resume_text = ""

    for page in reader.pages:

        resume_text += (
            page.extract_text() or ""
        ) + "\n"

    return resume_text


# ==========================================
# 5. READ JOB DESCRIPTION
# ==========================================

def read_job_description(jd_path):

    with open(
        jd_path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


# ==========================================
# 6. DETAILED SKILL COMPARISON
# ==========================================

def compare_skills_detailed(
    resume_skills,
    jd_skills
):

    # Normalize skills and remove duplicates
    resume_original = {
        normalize_skill(skill): skill.strip()
        for skill in resume_skills
    }

    jd_original = {
        normalize_skill(skill): skill.strip()
        for skill in jd_skills
    }

    resume_set = set(resume_original)
    jd_set = set(jd_original)

    # --------------------------------------
    # Exact and synonym matching
    # --------------------------------------

    exact_matches = resume_set.intersection(
        jd_set
    )

    match_details = []

    for skill in exact_matches:

        resume_name = resume_original[skill]
        jd_name = jd_original[skill]

        match_method = (
            "Exact Match"
            if resume_name.lower() == jd_name.lower()
            else "Alias Match"
        )

        match_details.append({
            "jd_skill": jd_name,
            "resume_skill": resume_name,
            "method": match_method,
            "similarity": None
        })

    # --------------------------------------
    # Remove already matched skills
    # --------------------------------------

    remaining_resume = [
        resume_original[skill]
        for skill in resume_set - exact_matches
    ]

    remaining_jd = [
        jd_original[skill]
        for skill in jd_set - exact_matches
    ]

    # --------------------------------------
    # Semantic matching
    # --------------------------------------

    semantic_matches = semantic_skill_match(
        remaining_resume,
        remaining_jd,
        threshold=0.72
    )

    semantic_matched_set = {
        normalize_skill(skill)
        for skill in semantic_matches
    }

    # Add semantic match details
    for jd_skill, details in semantic_matches.items():

        match_details.append({
            "jd_skill": jd_skill,
            "resume_skill": details["resume_skill"],
            "method": "Semantic Match",
            "similarity": details["similarity"]
        })

    # --------------------------------------
    # Combine all matches
    # --------------------------------------

    matched_set = (
        exact_matches | semantic_matched_set
    )

    missing_set = jd_set - matched_set

    # --------------------------------------
    # Weighted match percentage
    # --------------------------------------

    essential_skills = {
        "python",
        "machine learning",
        "deep learning",
        "sql",
        "natural language processing"
    }

    total_weight = 0
    matched_weight = 0

    for skill in jd_set:

        weight = (
            2 if skill in essential_skills else 1
        )

        total_weight += weight

        if skill in matched_set:
            matched_weight += weight

    match_percentage = (
        (matched_weight / total_weight) * 100
        if total_weight else 0.0
    )

    # --------------------------------------
    # Prepare readable skill names
    # --------------------------------------

    matched_skills = {
        jd_original[skill]
        for skill in matched_set
    }

    missing_skills = {
        jd_original[skill]
        for skill in missing_set
    }

    return (
        matched_skills,
        missing_skills,
        round(match_percentage, 2),
        match_details
    )


# ==========================================
# 7. ORIGINAL COMPARISON FUNCTION
# ==========================================

def compare_skills(resume_skills, jd_skills):

    matched, missing, percentage, _ = (
        compare_skills_detailed(
            resume_skills,
            jd_skills
        )
    )

    return matched, missing, percentage


# ==========================================
# 8. COMPLETE ANALYSIS PIPELINE
# ==========================================

def analyze_resume(resume_path, jd_path):

    # Read files
    resume_text = read_resume(resume_path)

    jd_text = read_job_description(jd_path)

    # Extract skills
    resume_skills = extract_skills(
        resume_text
    )

    jd_skills = extract_skills(
        jd_text
    )

    # Detailed skill comparison
    matched, missing, percentage, match_details = (
        compare_skills_detailed(
            resume_skills,
            jd_skills
        )
    )

    # Generate recommendations
    recommendations = recommend_skills(
        sorted(missing)
    )

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "match_percentage": percentage,
        "match_details": match_details,
        "recommendations": recommendations,
    }


# ==========================================
# 9. TEST PIPELINE
# ==========================================

if __name__ == "__main__":

    resume_path = (
        "data/data/resume/sample_resume_fixed.pdf"
    )

    jd_path = (
        "data/data/job_descriptions/sample_jd.txt"
    )

    try:

        results = analyze_resume(
            resume_path,
            jd_path
        )

        print("\n====================================")
        print("       AI RESUME GAP ANALYZER")
        print("====================================")

        print("\n1. RESUME SKILLS")

        for skill in results["resume_skills"]:
            print("-", skill)

        print("\n2. JOB DESCRIPTION SKILLS")

        for skill in results["jd_skills"]:
            print("-", skill)

        print("\n3. MATCHED SKILLS")

        for skill in results["matched_skills"]:
            print("-", skill)

        print("\n4. MISSING SKILLS")

        for skill in results["missing_skills"]:
            print("-", skill)

        print(
            "\n5. HYBRID SKILL MATCH: "
            f"{results['match_percentage']:.2f}%"
        )

        print("\n6. MATCHING DETAILS")

        for item in results["match_details"]:

            print("\nJob Skill:", item["jd_skill"])

            print(
                "Resume Skill:",
                item["resume_skill"]
            )

            print(
                "Matching Method:",
                item["method"]
            )

            if item["similarity"] is not None:

                print(
                    "Similarity Score:",
                    item["similarity"]
                )

        print("\n7. LEARNING RECOMMENDATIONS")

        for item in results["recommendations"]:

            print("\nSkill:", item["skill"])
            print("Priority:", item["priority"])

            print(
                "Recommendation:",
                item["recommendation"]
            )

        print("\n====================================")

    except Exception as error:

        print("\nAnalysis Error:", error)
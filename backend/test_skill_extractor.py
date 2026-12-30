from skill_extractor import extract_skills

text = """
I know Python, Machine Learning, Pandas, NumPy,
SQL, Scikit-learn, and Streamlit.
"""

skills = extract_skills(text)

print("Extracted Skills:", skills)
print("Total Skills Found:", len(skills))
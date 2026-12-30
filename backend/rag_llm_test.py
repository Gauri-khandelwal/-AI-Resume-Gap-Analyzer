import ollama

# This is the context retrieved from your resume
context = """
GAURI KHANDELWAL
Third-year B.E. Artificial Intelligence and Machine Learning student.

Technical Skills:
Python, Machine Learning, Pandas, NumPy, Scikit-learn, SQL, NLP,
Streamlit, Git and GitHub.

Projects:
Customer Churn Prediction using Machine Learning.
"""

question = "What skills does this candidate have?"

prompt = f"""
You are an AI Resume Gap Analyzer.

Answer the question ONLY using the resume context below.

Resume Context:
{context}

Question:
{question}

Give a short and clear answer.
"""

response = ollama.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response["message"]["content"])
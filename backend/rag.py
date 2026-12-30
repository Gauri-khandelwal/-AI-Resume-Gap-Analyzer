from retriever import retrieve


def build_context(query):

    results = retrieve(query)

    if not results:
        return "No sufficient evidence found."

    context = ""

    for result in results:

        context += (
            "Score: "
            + str(result["score"])
            + "\n"
        )

        context += (
            "Evidence: "
            + result["chunk"]
            + "\n\n"
        )

    return context


def build_prompt(query, context):

    prompt = f"""
You are a resume analysis assistant.

Use ONLY the provided evidence.

Do not invent skills, experience, projects,
technologies, or qualifications.

If the evidence is insufficient, say:
"Not enough evidence found in the resume."

Evidence:
{context}

Question:
{query}
"""

    return prompt


query = "Does the candidate have Python and Machine Learning experience?"

context = build_context(query)

prompt = build_prompt(query, context)

print("----- PROMPT -----")

print(prompt)
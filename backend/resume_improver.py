import ollama
import re


def improve_resume_bullet(bullet_point, job_description):

    try:
        if not bullet_point or not bullet_point.strip():
            return "Please enter a resume bullet point."

        if not job_description or not job_description.strip():
            return "Please enter a job description."

        original = bullet_point.strip()

        response = ollama.chat(
            model="resume-writer",
            messages=[
                {
                    "role": "user",
                    "content": f"""
Rewrite this resume bullet professionally.

Original bullet: {original}

Job description: {job_description}

Return ONLY the rewritten bullet point.
Do not explain anything.
Do not describe your reasoning.
"""
                }
            ],
            think=False,
            options={
                "temperature": 0,
                "num_predict": 100
            }
        )

        answer = response.get(
            "message", {}
        ).get("content", "").strip()

        # Reject reasoning-style responses
        reasoning_phrases = [
            "the key is",
            "the user",
            "let me think",
            "hmm",
            "the task",
            "we need to",
            "we are given",
            "looking at",
            "i need to",
            "i should",
            "the original",
            "the candidate",
            "the instruction"
        ]

        is_reasoning = any(
            phrase in answer.lower()
            for phrase in reasoning_phrases
        )

        # Accept only a short, plausible resume sentence
        if (
            answer
            and len(answer.split()) <= 35
            and not is_reasoning
            and "\n" not in answer
        ):
            return answer.strip('"').strip("'")

        # Safe fallback
        replacements = {
            "Created ": "Developed ",
            "Worked on ": "Contributed to ",
            "Made ": "Developed ",
            "Used ": "Utilized "
        }

        for old, new in replacements.items():
            if original.startswith(old):
                return new + original[len(old):]

        return original

    except Exception as error:
        print("RESUME IMPROVER ERROR:", error)
        return "Unable to improve resume bullet point."


if __name__ == "__main__":

    bullet = "Created a machine learning model using Python."

    jd = """
    AI/ML intern with Python, machine learning,
    data preprocessing and model evaluation skills.
    """

    result = improve_resume_bullet(bullet, jd)

    print("\n========== AI RESUME IMPROVER ==========")
    print("\nOriginal Bullet:")
    print(bullet)

    print("\nImproved Bullet:")
    print(result)

    print("\n========================================")
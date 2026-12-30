import ollama
import re


def generate_resume_summary(name, education, skills, projects, experience):

    prompt = f"""
    Write a professional resume summary in 3 to 4 sentences.

    Candidate: {name}
    Education: {education}
    Technical Skills: {skills}
    Projects: {projects}
    Experience: {experience}

    Rules:
    1. Write only the final professional summary.
    2. Do not explain your reasoning.
    3. Do not include introductions or headings.
    4. Do not invent achievements or experience.
    5. Use simple, professional resume language.
    """

    try:
        response = ollama.chat(
            model="qwen3:4b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            think=False,
            options={
                "temperature": 0.2,
                "num_predict": 180
            }
        )

        summary = response["message"]["content"].strip()

        # Remove reasoning tags if present
        summary = re.sub(
            r"<think>.*?</think>",
            "",
            summary,
            flags=re.DOTALL
        ).strip()

        # Remove Markdown formatting
        summary = summary.replace("```", "").strip()

        # Reject reasoning instead of a proper summary
        unwanted_phrases = [
            "okay, the user",
            "let me understand",
            "first, i need",
            "the user wants",
            "let me carefully",
            "i need to understand"
        ]

        if (
            not summary
            or any(phrase in summary.lower() for phrase in unwanted_phrases)
            or len(summary.split()) > 120
        ):
            raise ValueError("Invalid AI-generated summary")

        return summary

    except Exception:

        # Safe professional fallback
        return (
            f"{name} is an Artificial Intelligence and Machine Learning "
            f"student with knowledge of {skills}. "
            f"Has academic experience working on projects such as {projects}. "
            f"Interested in applying programming and machine learning skills "
            f"to develop practical technology solutions."
        )
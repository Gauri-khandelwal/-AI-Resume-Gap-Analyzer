import time
import ollama

from retriever import retrieve_from_resume


def generate_answer(query, resume_text):
    """
    Generate an answer using RAG and the uploaded resume.

    Parameters:
        query: User's question.
        resume_text: Text extracted from the uploaded resume.
    """

    try:
        # Step 1: Validate inputs
        if not query or not query.strip():
            return "Please enter a question."

        if not resume_text or not resume_text.strip():
            return "Please upload a readable PDF resume."

        print("\n" + "=" * 50)
        print("AI RESUME ANALYZER - RAG PIPELINE")
        print("=" * 50)

        total_start = time.perf_counter()

        # Step 2: Retrieve information from the uploaded resume
        print("\nRetrieving information from the uploaded resume...")

        retrieval_start = time.perf_counter()

        results = retrieve_from_resume(
            query=query,
            resume_text=resume_text,
            k=3,
            threshold=0.3
        )

        retrieval_time = time.perf_counter() - retrieval_start

        print(f"Retrieval time: {retrieval_time:.2f} seconds")

        # Step 3: Check retrieved results
        if not results:
            return (
                "I could not find sufficient relevant information "
                "in the uploaded resume to answer this question."
            )

        # Step 4: Prepare context
        context = "\n\n".join(
            result["chunk"]
            for result in results
            if result.get("chunk")
        )

        if not context.strip():
            return "No relevant resume information was retrieved."

        # Step 5: Create prompt
        prompt = f"""
Answer the question using only the resume information below.

Rules:
- Do not invent facts.
- Do not assume information that is not provided.
- If the answer is unavailable, say so clearly.
- Answer in 1 to 3 short sentences.
- Return only the final answer, not your reasoning.

RESUME INFORMATION:
{context}

QUESTION:
{query}

FINAL ANSWER:
"""

        # Step 6: Generate answer using Qwen3
        print("\nGenerating answer using Qwen3...")

        generation_start = time.perf_counter()

        response = ollama.chat(
            model="qwen3:4b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a resume analysis assistant. "
                        "Answer only from the provided resume context. "
                        "Never invent information. "
                        "Return only the final answer in at most "
                        "3 short sentences."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            think=False,
            options={
                "temperature": 0,
                "num_predict": 200
            }
        )

        generation_time = time.perf_counter() - generation_start

        # Step 7: Extract final answer
        message = response.get("message", {})
        answer = message.get("content", "").strip()

        if "</think>" in answer:
            answer = answer.split("</think>")[-1].strip()

        if not answer:
            print("Qwen3 returned an empty answer.")
            print("Thinking:", repr(message.get("thinking", "")))

            return (
                "The AI model did not generate a final answer. "
                "Please try again."
            )

        # Step 8: Display timing
        total_time = time.perf_counter() - total_start

        print("\n--- ANSWER TIMING ---")
        print(f"Retrieval: {retrieval_time:.2f} seconds")
        print(f"Generation: {generation_time:.2f} seconds")
        print(f"Total: {total_time:.2f} seconds")

        print("\nFINAL ANSWER:")
        print(answer)

        return answer

    except Exception as error:
        print("\nRAG PIPELINE ERROR:", str(error))

        return f"Unable to generate an answer: {error}"


if __name__ == "__main__":

    # Test using text from your existing sample resume.
    from pathlib import Path
    from pdf_parser import extract_text

    project_root = Path(__file__).resolve().parent.parent

    resume_path = (
        project_root
        / "data"
        / "data"
        / "resume"
        / "sample_resume_fixed.pdf"
    )

    if not resume_path.exists():
        print("Sample resume not found:", resume_path)

    else:
        resume_text = extract_text(str(resume_path))

        question = "What Machine Learning project has the candidate completed?"

        answer = generate_answer(
            query=question,
            resume_text=resume_text
        )

        print("\n===== FINAL RESULT =====")
        print(answer)
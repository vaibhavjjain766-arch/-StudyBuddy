from app.ai_engine import ai_engine
from app.vector_store import retrieve


def answer_from_notes(question):
    """
    Answer questions using retrieved study notes.
    """

    if not question or not question.strip():
        return "Please enter a valid question."

    try:
        # Retrieve relevant study note chunks
        results = retrieve(question, top_k=3)

        if not results:
            return "This topic is not covered in my notes."

        # Combine retrieved notes
        context = "\n\n".join(
            result["text"] for result in results
            if result.get("text")
        )

        if not context.strip():
            return "This topic is not covered in my notes."

        prompt = f"""
You are StudyBuddy, an AI study assistant.

STRICT RULES:
1. Answer using ONLY the provided study notes.
2. Do not use your outside knowledge.
3. Do not invent or assume missing information.
4. If the notes do not contain enough relevant
   information to answer, reply exactly:
   This topic is not covered in my notes.
5. Keep the answer simple and student-friendly.

STUDY NOTES:
{context}

QUESTION:
{question}

ANSWER:
"""

        response = ai_engine.generate_response(prompt)

        if not response:
            return "Unable to generate an answer from your notes."

        return response

    except Exception as error:
        return f"Unable to answer from notes: {error}"
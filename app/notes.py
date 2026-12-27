from app.ai_engine import ai_engine


class NotesSummarizer:
    """
    StudyBuddy AI Notes Summarizer.
    Summarizes study notes into simple language.
    """

    def summarize(self, notes):

        if not notes or not notes.strip():
            return "Please provide notes to summarize."

        try:

            prompt = f"""
            You are StudyBuddy AI Notes Summarizer.

            Summarize the following study notes.

            Instructions:
            1. Use simple English.
            2. Identify important points.
            3. Use headings and bullet points.
            4. Explain difficult terms simply.
            5. Highlight important definitions.
            6. Make the summary exam-friendly.
            7. Do not miss important information.

            STUDY NOTES:

            {notes}
            """

            response = ai_engine.generate_response(prompt)

            return response

        except Exception as e:

            return f"Notes summarization failed: {e}"


notes_summarizer = NotesSummarizer()
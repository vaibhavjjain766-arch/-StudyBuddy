from app.ai_engine import ai_engine


class ExamPreparation:
    """
    StudyBuddy AI Exam Preparation Mode.
    Generates exam-oriented questions and answers.
    """

    def prepare(self, subject, topic):

        if not subject or not topic:
            return "Please enter subject and topic."

        try:

            prompt = f"""
            You are StudyBuddy AI Exam Preparation Assistant.

            Subject: {subject}
            Topic: {topic}

            Help the student prepare for exams.

            Instructions:

            1. Generate important exam questions.
            2. Provide answers in simple English.
            3. Include 2-mark questions.
            4. Include 4-mark questions.
            5. Include 6-mark questions.
            6. Highlight important keywords.
            7. Include definitions and examples.
            8. Organize answers with headings.
            9. Focus on exam preparation.

            Make the content easy to understand.
            """

            response = ai_engine.generate_response(prompt)

            return response

        except Exception as e:

            return f"Exam preparation failed: {e}"


exam_preparation = ExamPreparation()
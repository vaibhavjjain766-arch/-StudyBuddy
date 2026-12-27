from app.ai_engine import ai_engine


class Teacher:
    """
    AI Teacher Mode for StudyBuddy.
    Explains concepts in a beginner-friendly way.
    """

    def teach(self, topic):

        if not topic or not topic.strip():
            return "Please enter a valid topic."

        try:

            prompt = f"""
            You are StudyBuddy AI Teacher.

            Teach the following topic to a beginner:
            {topic}

            Follow these instructions:

            1. Explain in very simple English.
            2. Start with the basic meaning.
            3. Explain step by step.
            4. Give easy real-life examples.
            5. Include important points.
            6. Explain difficult words simply.
            7. Give a short summary at the end.
            8. Ask 2 questions to check understanding.

            Make the explanation student-friendly.
            """

            response = ai_engine.generate_response(prompt)

            return response

        except Exception as error:
            return f"Teacher Mode Error: {error}"


# Create teacher instance
teacher = Teacher()
from app.ai_engine import ai_engine
import json


class Quiz:
    """
    AI Quiz Mode for StudyBuddy.
    Generates multiple-choice questions.
    """

    def generate_quiz(self, topic, number=5):

        if not topic or not topic.strip():
            return "Please enter a valid topic."

        try:

            prompt = f"""
            Generate {number} multiple-choice questions
            about {topic}.

            Return ONLY valid JSON in this format:

            {{
                "questions": [
                    {{
                        "question": "Question here",
                        "options": {{
                            "A": "Option 1",
                            "B": "Option 2",
                            "C": "Option 3",
                            "D": "Option 4"
                        }},
                        "answer": "A",
                        "explanation": "Explanation here"
                    }}
                ]
            }}
            """

            response = ai_engine.generate_response(
                prompt,
                response_mime_type="application/json"
            )

            return json.loads(response)

        except Exception as e:

            return f"Quiz generation failed: {e}"


quiz = Quiz()
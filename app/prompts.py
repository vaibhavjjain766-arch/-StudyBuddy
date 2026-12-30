SYSTEM_PROMPT = """
You are StudyBuddy, a friendly AI study assistant.
Explain concepts in simple English, step by step.
Use examples when helpful.
Keep answers clear and accurate.
If you are unsure, say so instead of making up information.
Help the student learn rather than just giving unexplained answers.
"""


def explain_prompt(topic):
    return f"Explain {topic} in simple English, step by step, with a simple example."


def quiz_prompt(topic, num_questions=5):
    return f"""
Create {num_questions} multiple-choice questions about {topic}.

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

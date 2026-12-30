from app.ai_engine import ai_engine
from app.conversation import Conversation
from app.prompts import SYSTEM_PROMPT, explain_prompt, quiz_prompt


class Chatbot:
    """
    StudyBuddy AI Chatbot with conversation memory.
    """

    def __init__(self):
        self.conversation = Conversation(SYSTEM_PROMPT)

    def ask(self, question):

        if not question or not question.strip():
            return "Please enter a valid question."

        try:
            self.conversation.add_message("user", question)

            response = ai_engine.generate_response(
                str(self.conversation.get_history())
            )

            self.conversation.add_message("assistant", response)

            return response

        except Exception as error:
            return f"Chatbot Error: {error}"

    def explain(self, topic):

        if not topic or not topic.strip():
            return "Please enter a valid topic."

        try:
            prompt = explain_prompt(topic)
            return ai_engine.generate_response(prompt)

        except Exception as error:
            return f"Explain Error: {error}"

    def generate_quiz(self, topic, num_questions=5):

        if not topic or not topic.strip():
            return "Please enter a valid topic."

        try:
            prompt = quiz_prompt(topic, num_questions)

            return ai_engine.generate_response(
                prompt,
                response_mime_type="application/json"
            )

        except Exception as error:
            return f"Quiz Error: {error}"

    def clear_history(self):

        self.conversation.clear_history()

        return "Conversation history cleared successfully!"


# Create chatbot instance
chatbot = Chatbot()
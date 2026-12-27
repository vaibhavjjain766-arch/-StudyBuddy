from app.ai_engine import ai_engine


class Chatbot:
    """
    StudyBuddy AI Chatbot with conversation memory.
    """

    def __init__(self):
        self.chat_history = []

    def ask(self, question):

        if not question or not question.strip():
            return "Please enter a valid question."

        try:

            prompt = f"""
            You are StudyBuddy, an intelligent AI study assistant.

            Instructions:
            1. Answer in simple English.
            2. Explain difficult concepts step by step.
            3. Give examples wherever useful.
            4. Help students understand concepts.
            5. Keep answers clear and organized.

            Previous Conversation:
            {self._get_history()}

            Student's Latest Question:
            {question}

            Provide a helpful answer.
            """

            response = ai_engine.generate_response(prompt)

            self.chat_history.append({
                "user": question,
                "assistant": response
            })

            return response

        except Exception as error:
            return f"Chatbot Error: {error}"

    def _get_history(self):

        history_text = ""

        for message in self.chat_history[-10:]:

            history_text += (
                f"Student: {message['user']}\n"
                f"StudyBuddy: {message['assistant']}\n"
            )

        return history_text

    def clear_history(self):

        self.chat_history.clear()

        return "Conversation history cleared successfully!"


# Create chatbot instance
chatbot = Chatbot()
from config.settings import get_gemini_client, GEMINI_MODEL


class AIEngine:
    """
    Central AI engine for StudyBuddy.
    Handles communication with Google Gemini.
    """

    def __init__(self):
        self.client = get_gemini_client()
        self.model = GEMINI_MODEL

    def generate_response(self, prompt, response_mime_type=None):

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        try:
            config = None

            if response_mime_type:
                config = {
                    "response_mime_type": response_mime_type
                }

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=config
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response.")

            return response.text

        except Exception as error:
            raise RuntimeError(
                f"AI generation failed: {error}"
            ) from error


# Create shared AI engine
ai_engine = AIEngine()
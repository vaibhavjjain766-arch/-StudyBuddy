import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# AI Model
GEMINI_MODEL = "gemini-3.5-flash-lite"


# Validate API Key
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. "
        "Please check your .env file."
    )


# Initialize Gemini Client
client = genai.Client(
    api_key=GEMINI_API_KEY
)


def get_gemini_client():
    """
    Returns the initialized Gemini client.
    """
    return client
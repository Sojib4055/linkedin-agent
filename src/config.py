import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_BASE = os.getenv("GROQ_API_BASE", "https://api.groq.com/openai/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")


def validate_config():
    """
    Simple sanity check to ensure required config exists.
    Call this once at startup.
    """
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set in .env")

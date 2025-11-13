from src.generator import generate_linkedin_post
from src.config import validate_config


def test_generation_runs():
    # This will fail if GROQ_API_KEY is not set in the environment
    validate_config()

    topic = "AI in Healthcare"
    language = "English"

    post = generate_linkedin_post(topic, language)

    assert isinstance(post, str)
    assert len(post) > 0

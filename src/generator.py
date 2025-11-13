"""
High-level function used by API and CLI to generate LinkedIn posts.
"""

from src.chain import get_linkedin_chain
from src.utils import validate_inputs, normalize_language


def generate_linkedin_post(topic: str, language: str) -> str:
    """
    Generate a LinkedIn-style post using the LangChain pipeline.

    :param topic: Topic of the post (e.g., "AI in Healthcare").
    :param language: Language of the post (e.g., "English", "Bengali").
    :return: Generated LinkedIn post text.
    """
    validate_inputs(topic, language)

    language = normalize_language(language)

    chain = get_linkedin_chain()

    # For LCEL chains we use .invoke with a dict of inputs
    post = chain.invoke({"topic": topic, "language": language})

    return post.strip()

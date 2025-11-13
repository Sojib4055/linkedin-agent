"""
Simple CLI entry point for local testing.

Usage:
    python -m src.main
"""

from src.config import validate_config
from src.generator import generate_linkedin_post


def main():
    validate_config()

    print("=== LinkedIn Post Generator (CLI) ===")
    topic = input("Enter topic (e.g., 'AI in Healthcare'): ").strip()
    language = input("Enter language (e.g., 'English', 'Bengali'): ").strip()

    print("\nGenerating post...\n")
    post = generate_linkedin_post(topic, language)

    print("=== Generated LinkedIn Post ===\n")
    print(post)
    print("\n===============================")


if __name__ == "__main__":
    main()

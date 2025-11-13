"""
LangChain pipeline setup for the LinkedIn post generator.
Using the new LCEL style: prompt | llm | parser
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.config import GROQ_API_KEY, GROQ_API_BASE, MODEL_NAME
from src.prompts import LINKEDIN_POST_TEMPLATE


def get_linkedin_chain():
    """
    Create and return a simple LCEL chain that:
    Prompt -> LLM -> String output
    """

    llm = ChatOpenAI(
        api_key=GROQ_API_KEY,
        base_url=GROQ_API_BASE,
        model=MODEL_NAME,
        temperature=0.7,      # a bit creative but not crazy
        max_tokens=600,       # enough for 2-4 paragraphs
    )

    prompt = ChatPromptTemplate.from_template(LINKEDIN_POST_TEMPLATE)
    parser = StrOutputParser()

    # LCEL pipeline: prompt -> llm -> text
    chain = prompt | llm | parser

    return chain

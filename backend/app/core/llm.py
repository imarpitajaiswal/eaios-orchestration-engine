import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Ensure local environment variables are loaded
load_dotenv()

def get_base_llm(temperature: float = 0.0) -> ChatGroq:
    """
    Instantiates a configurable Groq reasoning model.
    Model output is probabilistic; temperature is configurable.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("CRITICAL: GROQ_API_KEY is missing from the environment.")

    return ChatGroq(
        model_name=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        temperature=temperature,
        groq_api_key=api_key,
        max_retries=3
    )

# Singleton instance for general orchestration tasks
llm_router = get_base_llm()
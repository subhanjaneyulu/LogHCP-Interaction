from langchain_groq import ChatGroq

from core.config import GROQ_API_KEY


class LLMService:
    """
    Creates and manages the Groq LLM instance.
    """

    @staticmethod
    def get_llm():

        llm = ChatGroq(
            groq_api_key=GROQ_API_KEY,
            model_name="llama-3.3-70b-versatile",
            temperature=0.2,
            max_tokens=2048,
        )

        return llm
from langchain_core.tools import tool

from services.ai_service import AIService


@tool
def log_interaction(user_message: str):
    """
    Log a new HCP interaction.

    This tool extracts structured interaction details from
    a natural language conversation using the LLM.
    """

    extracted_data = AIService.extract_interaction(user_message)

    return {
        "status": "success",
        "message": "Interaction extracted successfully.",
        "interaction": extracted_data,
    }
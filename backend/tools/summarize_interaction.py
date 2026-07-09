from langchain_core.tools import tool

from services.ai_service import AIService


@tool
def summarize_interaction(notes: str):
    """
    Summarize an HCP interaction using the LLM.
    """

    extracted = AIService.extract_interaction(notes)

    return {
        "status": "success",
        "message": "Interaction summarized successfully.",
        "summary": extracted.get("discussion_summary", ""),
    }
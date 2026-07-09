from langchain_core.tools import tool

from services.ai_service import AIService


@tool
def generate_followup(context: str):
    """
    Generate AI-powered follow-up recommendations
    based on an HCP interaction.
    """

    followups = AIService.generate_followups(
        {
            "discussion_summary": context
        }
    )

    return {
        "status": "success",
        "message": "Follow-up recommendations generated successfully.",
        "followups": followups,
    }
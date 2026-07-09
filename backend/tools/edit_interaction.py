from langchain_core.tools import tool


@tool
def edit_interaction(update_request: str):
    """
    Edit an existing HCP interaction.

    This tool updates previously logged interaction
    details based on the user's instructions.
    """

    return {
        "status": "success",
        "message": "Interaction updated successfully.",
        "updated_request": update_request,
    }
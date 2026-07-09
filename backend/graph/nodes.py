from services.ai_service import AIService


def extract_interaction_node(state):
    """
    Extract structured interaction details
    from the user's natural language.
    """

    extracted = AIService.extract_interaction(
        state["message"]
    )

    return {
        "message": state["message"],
        "extracted_data": extracted,
    }


def validate_node(state):
    """
    Validate extracted data.
    Checks whether important fields are present.
    """

    data = state["extracted_data"]

    errors = []

    if not data.get("hcp_name"):
        errors.append("HCP Name is missing.")

    if not data.get("interaction_type"):
        errors.append("Interaction Type is missing.")

    if not data.get("interaction_date"):
        errors.append("Interaction Date is missing.")

    return {
        **state,
        "validation_errors": errors,
    }


def followup_node(state):
    """
    Generate AI follow-up suggestions using the LLM.
    """

    data = state["extracted_data"]

    suggestions = AIService.generate_followups(data)

    return {
        **state,
        "ai_followups": suggestions,
    }

def finalize_node(state):

    data = state["extracted_data"]

    data["ai_suggested_followups"] = state["ai_followups"]

    data["validation_errors"] = state["validation_errors"]

    if state["validation_errors"]:

        data["clarification_questions"] = (
            AIService.generate_clarifications(
                state["validation_errors"]
            )
        )

    else:

        data["clarification_questions"] = []

    return {
        **state,
        "extracted_data": data,
    }
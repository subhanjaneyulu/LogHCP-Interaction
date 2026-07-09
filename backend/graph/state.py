from typing import TypedDict


class InteractionState(TypedDict):
    message: str

    extracted_data: dict

    validation_errors: list

    ai_followups: list
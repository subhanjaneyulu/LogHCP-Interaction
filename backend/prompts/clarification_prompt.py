CLARIFICATION_PROMPT = """
You are an AI CRM assistant.

Some important interaction fields are missing.

Missing Fields:
{errors}

Generate short clarification questions for the sales representative.

Return ONLY a JSON array.

Example:

[
  "Who was the HCP?",
  "When did the meeting happen?",
  "What was the interaction type?"
]
"""
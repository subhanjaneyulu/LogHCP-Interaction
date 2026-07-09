FOLLOWUP_PROMPT = """
You are an AI CRM Assistant.

Based on the interaction details below, generate 3 practical follow-up actions.

Interaction:
{interaction}

Rules:
- Return ONLY a JSON array.
- Maximum 3 actions.
- No explanation.

Example:

[
  "Schedule a follow-up meeting in 2 weeks",
  "Share latest clinical study",
  "Send Product X brochure"
]
"""
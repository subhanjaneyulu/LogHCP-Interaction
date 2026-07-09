import json
import re


def parse_llm_json(text: str):
    """
    Extract JSON from LLM response.
    """

    text = text.strip()

    text = re.sub(r"^```json", "", text)
    text = re.sub(r"^```", "", text)
    text = re.sub(r"```$", "", text)

    text = text.strip()

    return json.loads(text)
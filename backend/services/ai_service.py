from datetime import date
from utils.json_parser import parse_llm_json
from langchain_core.prompts import ChatPromptTemplate
from prompts.extraction_prompt import EXTRACTION_PROMPT
from services.llm_service import LLMService
from prompts.clarification_prompt import CLARIFICATION_PROMPT
from prompts.followup_prompt import FOLLOWUP_PROMPT
import json

class AIService:
    """
    Handles AI-powered extraction from natural language.
    """

    @staticmethod
    def extract_interaction(user_message: str):

        llm = LLMService.get_llm()

        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", EXTRACTION_PROMPT),
                ("human", "{message}"),
            ]
        )

        chain = prompt | llm

        response = chain.invoke(
                {
                    "message": user_message,
                    "current_date": date.today().isoformat(),
                }
            )
        try:
            return parse_llm_json(response.content)

        except Exception:

            return {
                "raw_response": response.content
            }
    
    @staticmethod

    def generate_followups(interaction_data: dict):

        llm = LLMService.get_llm()

        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", FOLLOWUP_PROMPT),
                ("human", "{interaction}"),
            ]
        )

        chain = prompt | llm

        response = chain.invoke(
            {
                "interaction": json.dumps(interaction_data, indent=2)
            }
        )

        try:
            return json.loads(response.content)

        except Exception:
            return []
    @staticmethod
    
    def generate_clarifications(errors: list):

        llm = LLMService.get_llm()

        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", CLARIFICATION_PROMPT),
                ("human", "{errors}"),
            ]
        )

        chain = prompt | llm

        response = chain.invoke(
            {
                "errors": "\n".join(errors)
            }
        )

        try:
            return json.loads(response.content)

        except Exception:
            return []
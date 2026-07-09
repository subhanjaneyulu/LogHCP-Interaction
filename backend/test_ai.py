from services.ai_service import AIService

message = """
Today I met Dr Rao.

We discussed Product X.

He showed positive interest.

Shared brochure.

Follow up next Tuesday.
"""

response = AIService.extract_interaction(message)

print(response)
from services.llm_service import LLMService

llm = LLMService.get_llm()

response = llm.invoke("Reply only with the word: Working")

print(response.content)
from fastapi import APIRouter

from graph.workflow import graph
from schemas.chat import ChatRequest, ChatResponse

router = APIRouter(
    prefix="/chat",
    tags=["AI Assistant"],
)


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    result = graph.invoke(
        {
            "message": request.message,
            "extracted_data": {}
        }
    )

    return ChatResponse(
        response="Interaction extracted successfully.",
        form_data=result["extracted_data"],
    )
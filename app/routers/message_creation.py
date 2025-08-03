from fastapi import APIRouter, HTTPException
from graphs.message_creation.graph import build_message_creation_graph
from schemas.message_creation import MessageCreationRequest, MessageCreationResponse

router = APIRouter(prefix="/messages", tags=["Messages"])

@router.post("/", response_model=MessageCreationResponse)
def create_message(payload: MessageCreationRequest):
    try:
        graph = build_message_creation_graph()
        result = graph.invoke(payload.dict())
        return MessageCreationResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

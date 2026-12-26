import hashlib
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from app.agents.graph import app_graph
from app.api.endpoints.auth import oauth2_scheme, get_current_user
from app.models.user import User
from langchain_core.messages import HumanMessage
from starlette.concurrency import run_in_threadpool

router = APIRouter()
logger = logging.getLogger(__name__)

class ChatInput(BaseModel):
    message: str = Field(min_length=1, max_length=20000)

class ChatResponse(BaseModel):
    response: str

@router.post("/invoke", response_model=ChatResponse)
async def invoke_orchestration_engine(
    payload: ChatInput,
    token: str = Depends(oauth2_scheme),
    user: User = Depends(get_current_user),
):
    try:
        session = hashlib.sha256(token.encode("utf-8")).hexdigest()
        config = {"configurable": {"thread_id": f"{user.id}:{session}"}}
        initial_state = {"messages": [HumanMessage(content=payload.message)]}
        output_state = await run_in_threadpool(app_graph.invoke, initial_state, config=config)
        return ChatResponse(response=output_state["messages"][-1].content)
    except Exception:
        logger.error("Orchestration request failed")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail="Orchestration request failed")

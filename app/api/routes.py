from fastapi import APIRouter, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.agents.workflows.main_workflow import app_graph
from langchain_core.messages import HumanMessage

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Chuẩn bị input cho Graph
        initial_state = {
            "messages": [HumanMessage(content=request.message)],
            "next_step": ""
        }
        
        # Chạy luồng LangGraph
        result = app_graph.invoke(initial_state)
        
        # Lấy tin nhắn cuối cùng (đầu ra của hệ thống)
        final_message = result["messages"][-1].content
        agent_used = result.get("next_step", "unknown")
        
        return ChatResponse(
            response=final_message,
            agent_type=agent_used
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
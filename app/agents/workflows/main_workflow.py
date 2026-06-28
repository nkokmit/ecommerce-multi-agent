import os
from typing import Annotated, TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolExecutor, ToolInvocation
from app.tools.order_tools import get_order_status
import json

load_dotenv()

# 1. Định nghĩa State (Trạng thái của đồ thị)
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], "add_messages"]
    next_step: str

# Khởi tạo model và tools
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
tools = [get_order_status]
tool_executor = ToolExecutor(tools)

# LLM cho Order Agent (được cấp quyền dùng tool)
order_agent_llm = llm.bind_tools(tools)

# 2. Các Node xử lý
def router_node(state: AgentState):
    """Phân loại câu hỏi của khách hàng"""
    messages = state["messages"]
    last_message = messages[-1].content
    
    prompt = f"""Bạn là người điều phối E-commerce. Dựa vào tin nhắn sau, hãy quyết định chuyển cho ai:
    - Nếu hỏi về tình trạng đơn hàng, vận chuyển, đổi trả: trả về chữ 'order'
    - Nếu hỏi tư vấn sản phẩm, cấu hình, giá bán: trả về chữ 'product'
    Chỉ trả lời 1 từ duy nhất, không giải thích.
    Tin nhắn: {last_message}"""
    
    response = llm.invoke([SystemMessage(content=prompt)])
    decision = response.content.strip().lower()
    
    next_step = "order_agent" if decision == "order" else "product_agent"
    return {"next_step": next_step}

def product_agent_node(state: AgentState):
    """Xử lý các câu hỏi về sản phẩm (Thực tế sẽ nối với RAG ở đây)"""
    messages = state["messages"]
    system_msg = SystemMessage(content="Bạn là chuyên gia tư vấn sản phẩm. Hãy trả lời ngắn gọn, nhiệt tình.")
    response = llm.invoke([system_msg] + messages)
    return {"messages": [response]}

def order_agent_node(state: AgentState):
    """Xử lý đơn hàng, có khả năng gọi tool"""
    messages = state["messages"]
    system_msg = SystemMessage(content="Bạn là nhân viên hỗ trợ đơn hàng. Hãy dùng tool để tra cứu nếu khách cung cấp mã đơn (VD: ORD123).")
    response = order_agent_llm.invoke([system_msg] + messages)
    return {"messages": [response]}

def tool_node(state: AgentState):
    """Thực thi công cụ nếu Agent yêu cầu"""
    messages = state["messages"]
    last_message = messages[-1]
    
    if not last_message.tool_calls:
        return {"messages": []}
        
    tool_call = last_message.tool_calls[0]
    action = ToolInvocation(
        tool=tool_call["name"],
        tool_input=tool_call["args"]
    )
    # Gọi hàm Python tương ứng
    response = tool_executor.invoke(action)
    
    # Trả kết quả về cho LLM
    tool_message = AIMessage(content=str(response), name=action.tool, tool_call_id=tool_call["id"])
    return {"messages": [tool_message]}

# 3. Điều hướng linh hoạt (Conditional Edges)
def route_after_router(state: AgentState):
    return state["next_step"]

def route_after_order_agent(state: AgentState):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

# 4. Lắp ráp Graph
workflow = StateGraph(AgentState)

workflow.add_node("router", router_node)
workflow.add_node("product_agent", product_agent_node)
workflow.add_node("order_agent", order_agent_node)
workflow.add_node("tools", tool_node)

workflow.set_entry_point("router")

workflow.add_conditional_edges("router", route_after_router, {
    "order_agent": "order_agent",
    "product_agent": "product_agent"
})
workflow.add_conditional_edges("order_agent", route_after_order_agent, {
    "tools": "tools",
    END: END
})
workflow.add_edge("tools", "order_agent")
workflow.add_edge("product_agent", END)

# Compile thành ứng dụng hoàn chỉnh
app_graph = workflow.compile()
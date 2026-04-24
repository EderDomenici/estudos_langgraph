from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from src.core.state import AgentState
from src.agent.nodes import call_model
from src.tools.api_interna import find_product, get_employee_info
from src.agent.nodes import request_approval

builder = StateGraph(AgentState)

tools = [find_product, get_employee_info]
tool_node = ToolNode(tools)

builder.add_node("agent_node", call_model)
builder.add_node("request_approval", request_approval)
builder.add_node("tools", tool_node)

builder.add_edge(START, "agent_node")

builder.add_conditional_edges(
    "agent_node",
    tools_condition,
    {"tools": "request_approval", END: END}
)

builder.add_edge("request_approval", "tools")

builder.add_edge("tools", "agent_node")

graph = builder.compile()

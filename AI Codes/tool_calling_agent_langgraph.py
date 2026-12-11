from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition


# 1. Define a tool the LLM can decide to call.
@tool
def get_order_status(order_id: str) -> str:
    """Look up the shipping status of an order by its ID."""
    return f"Order {order_id} is out for delivery."


tools = [get_order_status]
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools(tools)


# 2. Agent node: LLM decides either to reply directly OR to call a tool.
def agent_node(state: MessagesState):
    return {"messages": [llm.invoke(state["messages"])]}


# 3. Build the LangGraph workflow:
#    START -> agent -> (if tool_calls: tools -> agent, else: END)
graph = StateGraph(MessagesState)
graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode(tools))

graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)  # Routes to "tools" or END automatically
graph.add_edge("tools", "agent")                     # After tool runs, return result to agent

app = graph.compile()
# Example usage (requires OPENAI_API_KEY):
# out = app.invoke({"messages": [("user", "Where is order #12345?")]})
# print(out["messages"][-1].content)

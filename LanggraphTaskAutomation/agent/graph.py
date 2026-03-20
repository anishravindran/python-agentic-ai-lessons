from langgraph.graph import StateGraph
from LanggraphTaskAutomation.agent.state import AgentState
from LanggraphTaskAutomation.agent.nodes import decide_and_extract, tool_node

workflow = StateGraph(AgentState)
workflow.add_node("decide", decide_and_extract)
workflow.add_node("tool", tool_node)

workflow.set_entry_point("decide")
workflow.add_edge("decide", "tool")

app = workflow.compile()
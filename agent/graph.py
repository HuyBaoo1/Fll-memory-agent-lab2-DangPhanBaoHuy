from langgraph.graph import StateGraph, END
from .state import MemoryState
from .router import retrieve_memory_node, generate_response_node, update_memory_node

def build_graph():
    workflow = StateGraph(MemoryState)
    
    # Thêm Nodes
    workflow.add_node("retrieve", retrieve_memory_node)
    workflow.add_node("generate", generate_response_node)
    workflow.add_node("update", update_memory_node)
    
    # Khai báo Edges
    workflow.set_entry_point("retrieve")
    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", "update")
    workflow.add_edge("update", END)
    
    return workflow.compile()
from typing import TypedDict, List, Dict, Any

class MemoryState(TypedDict):
    messages: List[Dict[str, str]]
    user_profile: Dict[str, Any]
    episodes: List[Dict[str, Any]]
    semantic_hits: List[str]
    memory_budget: int
    current_input: str
    agent_response: str
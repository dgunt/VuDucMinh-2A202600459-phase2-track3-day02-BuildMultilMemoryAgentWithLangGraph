from typing import TypedDict, List, Dict, Any


class MemoryState(TypedDict):
    """
    Shared state for the memory agent.

    messages:
        Recent conversation messages.

    user_profile:
        Long-term profile facts about the user.

    episodes:
        Episodic memories, such as completed tasks or previous outcomes.

    semantic_hits:
        Retrieved knowledge from semantic memory.

    memory_budget:
        Simple budget for memory context.
    """

    messages: List[Dict[str, str]]
    user_profile: Dict[str, Any]
    episodes: List[Dict[str, Any]]
    semantic_hits: List[Dict[str, str]]
    memory_budget: int


def create_initial_state() -> MemoryState:
    return {
        "messages": [],
        "user_profile": {},
        "episodes": [],
        "semantic_hits": [],
        "memory_budget": 1200
    }
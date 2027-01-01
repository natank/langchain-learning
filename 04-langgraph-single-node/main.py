import random
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

ADJECTIVES = [
    "swift", "quiet", "brave", "clever", "golden",
    "ancient", "gentle", "fierce", "bright", "curious",
]
NOUNS = [
    "falcon", "river", "lantern", "mountain", "compass",
    "harbor", "forest", "comet", "anchor", "meadow",
]


class State(TypedDict):
    # No reducer: whatever a node returns for "messages" replaces the old value.
    messages: list[dict]


def respond(state: State) -> dict:
    """Ignore the incoming messages and reply with a random 'adjective noun'."""
    content = f"{random.choice(ADJECTIVES)} {random.choice(NOUNS)}"
    return {"messages": [{"role": "assistant", "content": content}]}


builder = StateGraph(State)
builder.add_node("respond", respond)
builder.add_edge(START, "respond")
builder.add_edge("respond", END)
graph = builder.compile()

result = graph.invoke({"messages": [{"role": "user", "content": "say something"}]})
print(result["messages"][-1]["content"])

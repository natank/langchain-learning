# 04-langgraph-single-node

## Goal
First LangGraph program: build the smallest possible graph (one node) to learn the core concepts: **state**, **node**, **edges** (`START`, `END`), and **compile/invoke**.

## Design constraints
- LangGraph, with a single node.
- **No LLM and no API key.** The node produces its content from hardcoded lists, so the app is free, offline and deterministic in structure (random in content).
- The generated content is logged to the console.

## Behavior
1. The graph is invoked with this input state:

```python
{"messages": [{"role": "user", "content": "say something"}]}
```

2. The single node ignores the user's text and returns a message of the same shape, with role `assistant` and random content:

```python
{"messages": [{"role": "assistant", "content": "<adjective> <noun>"}]}
```

3. `<adjective>` and `<noun>` are each picked at random from a hardcoded list of 10 items.
4. The generated content is printed to the console.

Example output:

```
swift falcon
```

## Word lists (proposed, 10 each)
- Adjectives: `swift`, `quiet`, `brave`, `clever`, `golden`, `ancient`, `gentle`, `fierce`, `bright`, `curious`
- Nouns: `falcon`, `river`, `lantern`, `mountain`, `compass`, `harbor`, `forest`, `comet`, `anchor`, `meadow`

## Graph
```
START -> respond -> END
```
- One node, `respond`, one path, no conditional edges.

## Plan
- Folder: `04-langgraph-single-node/`, with its own `.venv`, `requirements.txt`, README. No `.env` or `.env.example` needed (no secrets).
- Dependencies: `langgraph` only.
- State: a `TypedDict` with `messages: list[dict]` (no reducer, so each node return overwrites the key).
- Node `respond(state) -> dict`: picks `random.choice` from each list and returns `{"messages": [{"role": "assistant", "content": f"{adj} {noun}"}]}`.
- Build: `StateGraph(State)`, `add_node("respond", respond)`, `add_edge(START, "respond")`, `add_edge("respond", END)`, then `.compile()`.
- Run: `result = graph.invoke({"messages": [{"role": "user", "content": "say something"}]})`.
- Log: print the content of `result["messages"][-1]` (the only message left in the final state).

## Decisions (confirmed by owner)
1. **State:** the user message is ignored. A plain `messages: list[dict]` with **no reducer**, so the node's output *replaces* the list and the final state holds only the assistant dict (`{"role": "assistant", "content": "<adjective> <noun>"}`). No `add_messages`.
2. **Logging:** print once after `invoke`, from the final state.
3. **Word lists:** the ones proposed above.

## Out of scope
LLM calls, tools, conditional edges, multiple nodes, checkpointing/memory, streaming.

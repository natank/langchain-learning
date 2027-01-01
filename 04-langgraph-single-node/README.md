# 04-langgraph-single-node

The smallest possible LangGraph program: one node (`respond`) between `START` and `END`. The node ignores the input message and returns an assistant message whose content is a random `adjective noun` from two hardcoded lists. The app prints that content, e.g.:

```
swift falcon
```

No LLM, no API key, no `.env` needed.

Spec: `../_docs/04-langgraph-single-node/spec.md`

## Run

From inside this folder:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

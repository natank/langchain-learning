# 01-hello-llm

Sends a hardcoded message to an OpenAI model via LangChain and prints the answer.

Spec: `../_docs/01-hello-llm/spec.md`

## Run

From inside this folder:

```bash
cp .env.example .env        # then put your real OPENAI_API_KEY in .env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

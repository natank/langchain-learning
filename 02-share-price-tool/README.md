# 02-share-price-tool

Tool calling with one fake tool (no external APIs). A hardcoded question, `What is the share price of Amazon?`, goes to the LLM, which calls `get_share_price`. The app runs the tool and the model prints the answer, e.g.:

```
Amazon (AMZN) is at **$198.00** per share
```

Spec: `../_docs/02-share-price-tool/spec.md`

## Run

From inside this folder:

```bash
cp .env.example .env        # then put your real OPENAI_API_KEY in .env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

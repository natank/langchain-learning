# 02-share-price-tool

Tool calling with two fake tools (no external APIs). The user picks a question from a menu; the LLM chooses which tool to call (`get_share_price` or `get_weather`), the app runs it, and the model prints the answer.

| Menu | Question sent | Example output |
|------|---------------|----------------|
| `1` | What is the share price of Amazon? | `Amazon (AMZN) is at **$198.00** per share` |
| `2` | What is the weather in Paris? | `Weather in Paris: **18°C**, partly cloudy, light wind` |

Any other input prints an error and exits without calling the LLM.

Spec: `../_docs/02-share-price-tool/spec.md`
Change proposals: `../_docs/02-share-price-tool/ecp-001-add-weather-tool.md`

## Run

From inside this folder:

```bash
cp .env.example .env        # then put your real OPENAI_API_KEY in .env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py              # then choose 1 or 2
```

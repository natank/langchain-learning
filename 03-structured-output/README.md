# 03-structured-output

Asks the LLM a hardcoded question and gets back a typed Pydantic `Company` object (`name`, `ticker`, `founded_year`), which is printed to the console, e.g.:

```
name='Amazon.com, Inc.' ticker='AMZN' founded_year=1994
```

Spec: `../_docs/03-structured-output/spec.md`

## Run

From inside this folder:

```bash
cp .env.example .env        # then put your real OPENAI_API_KEY in .env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

# 03-structured-output

## Goal
Learn LangChain structured output: ask the LLM a question and get back a typed Pydantic object instead of free text.

## Design constraints
- LangChain with OpenAI as the LLM provider (same as 01 and 02).
- Structured output through a Pydantic model.
- The answer is logged to the console.

## Behavior
1. A hardcoded question: `Tell me about the amazon technology company`
2. The model returns an instance of the `Company` class.
3. The app prints the result to the terminal.

## Schema

```python
class Company(BaseModel):
    """Basic facts about a company."""
    name: str = Field(description="Official company name")
    ticker: str = Field(description="Stock ticker symbol")
    founded_year: int = Field(description="Year the company was founded")
```

Field descriptions are sent to the model, so it knows what each field means.

## Plan
- Folder: `03-structured-output/`, with its own `.venv`, `requirements.txt`, `.env.example`, README.
- Dependencies: `langchain-openai`, `pydantic`, `python-dotenv`.
- Model: `ChatOpenAI(model="gpt-4o-mini")`, then `.with_structured_output(Company)`.
- Flow: `company = structured_llm.invoke(QUESTION)`, which returns a `Company` object (not a string).
- Expected result for the hardcoded question, as an example (the app does not hardcode it):

```
name='Amazon.com, Inc.' ticker='AMZN' founded_year=1994
```

## Open questions (my defaults if you don't object)
1. **Console format:** print the object's default representation, as in the example above (alternative: pretty JSON via `company.model_dump_json(indent=2)`, or one labeled line per field).
2. **Mechanism:** `with_structured_output(Company)` with its default settings, as the simplest way in LangChain.

## Out of scope
Prompt templates, tools, nested or list schemas, validation retries, streaming.

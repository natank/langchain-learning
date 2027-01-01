# 02-share-price-tool

## Goal
Learn LangChain tool calling: a user asks for a company's share price, the LLM decides to call a `get_share_price` tool, and the app prints a formatted answer.

## Design constraints
- LangChain with OpenAI as the LLM provider (same as 01).
- The tool returns a **fake** price. No external API calls.
- The LLM (not our code) picks the tool.
- Input is a LangChain `HumanMessage`.

## Behavior
1. The app sends a hardcoded `HumanMessage`: `What is the share price of Amazon?`
2. The model, with the tool bound, responds with a tool call.
3. The app executes the tool with the model's arguments.
4. The tool result goes back to the model (as a `ToolMessage`), which writes the final answer.
5. The answer is printed in the terminal.

Target output format:

```
Amazon (AMZN) is at **$198.00** per share
```

## Tool: `get_share_price`
- Defined with the `@tool` decorator, with a docstring so the model knows when to use it.
- Input: `ticker: str` (the model resolves "Amazon" to `AMZN`).
- Output: a fake price, looked up in a small hardcoded dict (e.g. `AMZN: 198.00`, `AAPL`, `MSFT`, `GOOGL`). Unknown tickers return a "not found" message, so the model can say so.
- Deterministic (fixed values, no randomness), so runs are repeatable.

## Plan
- Folder: `02-share-price-tool/`, with its own `.venv`, `requirements.txt`, `.env.example`, README.
- Dependencies: `langchain-openai`, `langchain-core`, `python-dotenv`.
- Model: `ChatOpenAI(model="gpt-4o-mini")`, then `.bind_tools([get_share_price])`.
- Flow, written out explicitly so the tool-calling loop is visible (no agent framework):
  1. `ai_msg = llm_with_tools.invoke([human_msg])`
  2. For each `tool_call` in `ai_msg.tool_calls`, run the tool and build a `ToolMessage`.
  3. `final = llm_with_tools.invoke([human_msg, ai_msg, *tool_messages])`
  4. `print(final.content)`
- Output format is enforced through a system message: "Answer in the format: `<Company> (<TICKER>) is at **$<price>** per share`".

## Decisions (confirmed by owner)
1. **Input:** hardcoded message in the code, no user input.
2. **Fake prices:** a small fixed dict.
3. **Loop style:** manual single round-trip, no LangGraph (and no `create_agent`).

## Out of scope
Real market data, multiple tool calls in one turn, memory, error retries, streaming.

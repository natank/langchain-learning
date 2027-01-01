# ECP-001: Add a weather tool and a menu to 02-share-price-tool

| Field | Value |
|-------|-------|
| Status | **Proposed, awaiting owner approval** |
| App | `02-share-price-tool` |
| Baseline | `_docs/02-share-price-tool/spec.md` |
| Type | Refactor / feature extension |

## 1. Summary
Extend app 02 so the user picks one of two hardcoded questions from a menu (`1` = share price, `2` = weather report). The model now has **two** tools bound and must choose the right one for the question. The weather tool returns a fictional report, with no external API.

## 2. Motivation
App 02 only has one tool, so the model never really *chooses*. With two tools, the learning goal becomes tool **selection**: the same code path and the same LLM call handle different questions, and the model routes each to the correct tool.

## 3. Current behavior
- One hardcoded `HumanMessage` ("What is the share price of Amazon?").
- One tool bound: `get_share_price`.
- Output format pinned by the system message to the share-price format only.

## 4. Proposed behavior

### 4.1 User input
On start the app prints a menu and reads one line:

```
1) Share price
2) Weather report
Choose 1 or 2:
```

| Input | HumanMessage sent (hardcoded) |
|-------|-------------------------------|
| `1` | `What is the share price of Amazon?` (unchanged) |
| `2` | `What is the weather in Paris?` |

Any other input prints `Invalid choice, enter 1 or 2.` and exits with a non-zero code. No message is sent to the LLM.

### 4.2 Tools (both bound on every run)
- `get_share_price(ticker: str)`: unchanged.
- `get_weather(city: str)` (new): `@tool` with a docstring, returns a fictional report from a small fixed dict, e.g.

| City | Fake report |
|------|-------------|
| Paris | `Paris: 18°C, partly cloudy, light wind` |
| London | `London: 14°C, light rain, moderate wind` |
| New York | `New York: 22°C, sunny, calm` |
| Tokyo | `Tokyo: 26°C, humid, scattered showers` |

Unknown cities return `No weather report found for <city>.` Values are fixed, so runs are repeatable.

### 4.3 Tool selection
The choice is made **by the LLM, not our code**. The menu selects only the *question*; both tools are always bound with `bind_tools([get_share_price, get_weather])`. Our code never maps `1` to a tool.

### 4.4 Output formats
The system message is updated to describe both formats:

- Share price: `<Company> (<TICKER>) is at **$<price>** per share` (unchanged)
- Weather: `Weather in <City>: **<temp>**, <conditions>` (e.g. `Weather in Paris: **18°C**, partly cloudy, light wind`)

### 4.5 Flow (unchanged shape)
1. Read menu choice, build `HumanMessage`.
2. `ai_msg = llm_with_tools.invoke([system, human])`
3. Run each requested tool call via a `tools_by_name` dict that now has two entries, append `ToolMessage`s.
4. `final = llm_with_tools.invoke(messages)`, print `final.content`.

## 5. Scope of changes

| File | Change |
|------|--------|
| `02-share-price-tool/main.py` | Add `get_weather` tool and fake data, menu input, second human message, updated system message, register second tool. |
| `02-share-price-tool/README.md` | Describe the menu and both outputs; run instructions now interactive. |
| `_docs/02-share-price-tool/spec.md` | Update behavior, tools and decisions to match this ECP (after approval). |
| Root `README.md` | Update the journey-log row for 02. |

No new dependencies. `requirements.txt` and `.env.example` are unchanged.

## 6. Impact on earlier decisions
The approved spec decided "hardcoded message, no input". This ECP **partly supersedes** that. The questions stay hardcoded, but the user now chooses between two of them at runtime. Still unchanged: fixed fake data, no LangGraph, manual tool-call loop.

## 7. Risks
- The model might answer without calling a tool. Mitigated by the system message ("always use a tool for prices and weather").
- A prompt change could degrade the share-price format. Mitigated by a manual check of both menu options after implementation.

## 8. Test plan (manual, needs API key)
1. Choose `1`: expect `Amazon (AMZN) is at **$198.00** per share`.
2. Choose `2`: expect `Weather in Paris: **18°C**, partly cloudy, light wind`.
3. Enter `3` or `abc`: expect the invalid-choice message and no API call.

## 9. Open questions (my defaults if you don't object)
1. **Weather question:** fixed to Paris. (Alternative: ask for the city as a second prompt.)
2. **Folder name:** keep `02-share-price-tool` even though it now covers weather too. (Alternative: rename to something like `02-multi-tool`, which also changes the docs path and journey log.)
3. **Invalid input:** exit with an error message. (Alternative: re-prompt until valid.)

## 10. Rollback
Revert `main.py` and `README.md` of app 02 to the pre-ECP version. No data or dependency changes are involved.

## 11. Approval

- [x] Owner approval to implement

# 01-hello-llm

## Goal
First LangChain program: send a single message to an LLM and log the answer in the terminal.

## Design constraint
Use LangChain with OpenAI as the LLM provider.

## Behavior
- The message is hardcoded: `in one sentence, what does it mean for an ai agent to be autonomus`
- The app sends it to the model and prints the answer to the terminal.

## Plan
- `ChatOpenAI` (`langchain-openai`), model `gpt-4o-mini`
- `python-dotenv` loads `OPENAI_API_KEY` from the app's own `.env`
- Single `llm.invoke(...)` call, print `response.content`

## Out of scope
Prompt templates, chains, memory, tools, user input.

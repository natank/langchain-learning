from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()

FAKE_PRICES = {
    "AMZN": 198.00,
    "AAPL": 227.50,
    "MSFT": 415.25,
    "GOOGL": 172.80,
}


@tool
def get_share_price(ticker: str) -> str:
    """Get the current share price of a company by its stock ticker symbol (e.g. AMZN for Amazon)."""
    price = FAKE_PRICES.get(ticker.upper())
    if price is None:
        return f"No price found for ticker {ticker}."
    return f"{ticker.upper()}: ${price:.2f}"


SYSTEM = SystemMessage(
    content=(
        "Always use a tool to look up share prices; never answer from memory. "
        "Answer in exactly this format: "
        "<Company> (<TICKER>) is at **$<price>** per share"
    )
)

HUMAN = HumanMessage(content="What is the share price of Amazon?")

tools = [get_share_price]
tools_by_name = {t.name: t for t in tools}

llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools(tools)

messages = [SYSTEM, HUMAN]

# 1. The model decides to call the tool (and with what arguments)
ai_msg = llm_with_tools.invoke(messages)
messages.append(ai_msg)

# 2. Run each requested tool call and report the result back
for tool_call in ai_msg.tool_calls:
    result = tools_by_name[tool_call["name"]].invoke(tool_call["args"])
    messages.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))

# 3. The model writes the final answer using the tool result
final = llm_with_tools.invoke(messages)
print(final.content)

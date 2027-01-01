from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

load_dotenv()

QUESTION = "Tell me about the amazon technology company"


class Company(BaseModel):
    """Basic facts about a company."""

    name: str = Field(description="Official company name")
    ticker: str = Field(description="Stock ticker symbol")
    founded_year: int = Field(description="Year the company was founded")


llm = ChatOpenAI(model="gpt-4o-mini")
structured_llm = llm.with_structured_output(Company)

company = structured_llm.invoke(QUESTION)
print(company)

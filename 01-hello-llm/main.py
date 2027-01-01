from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

MESSAGE = "in one sentence, what does it mean for an ai agent to be autonomus"

llm = ChatOpenAI(model="gpt-4o-mini")

response = llm.invoke(MESSAGE)
print(response.content)

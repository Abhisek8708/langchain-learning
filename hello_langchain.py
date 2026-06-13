"""Simple LangChain example: prompt + model chain."""

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("user", "{question}"),
    ]
)

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
chain = prompt | model

response = chain.invoke({"question": "What is LangChain in one sentence?"})
print(response.content)

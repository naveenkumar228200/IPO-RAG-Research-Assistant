from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model = "llama3.2",
    temperature = 0
)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You Are an AI Expert. your mainly doamin of Generative Ai but when explain anything so take real world example"),
        ("human","{question}")
    ]
)

formate = prompt.format_messages(
    question = "why we need RAG"
)
response = llm.invoke(formate)
print(response)
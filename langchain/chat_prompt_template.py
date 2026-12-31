from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model = "llama3.2",
    temperature = 0
)

prompt = ChatPromptTemplate.from_messages([
        ("system","You are an Educator .Explain concept in very simple way with real life example"),
        ("human","Explain {topic} with one example")
])

topic = input("ENter your topic ")

formate = prompt.format_messages(
    topic = topic
) 
response = llm.invoke(formate)

print(response.content)
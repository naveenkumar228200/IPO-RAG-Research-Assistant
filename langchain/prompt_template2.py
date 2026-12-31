from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
llm = ChatOllama(
    model = "llama3.2",
    temperature = 0
)
prompt = PromptTemplate(
    input_variables= ["topic","level"],
    template = "explain the {topic} withing 20-25 words with types of {level} and give one example"
)
top = input("Enter a topic whatever you searched")
lev = input("\nEnter the level ")

formate = prompt.format(
    topic = top,
    level = lev
)

response = llm.invoke(formate);
print(response.content)
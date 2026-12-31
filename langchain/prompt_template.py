from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
llm = ChatOllama(
    model = "llama3.2",
    temperature = 0
)

prompt = PromptTemplate(
    input_variables = ["Topic"],
    template = "Explain {topic} in simple and easy language in just 80-100 words with one example"
)

formatted_prompt = prompt.format(
    topic = "DRHP"
)

print(formatted_prompt)
response = llm.invoke(formatted_prompt)

print(response.content)
def get_ipo_price(company: str):
    """Get the IPO price of a company."""
    return f"The IPO price of {company} is ₹200 per share."

def get_eps(company:str):
    return 10

import ollama
messages = [
    {
        "role": "system",
        "content": (
            "You are an IPO research assistant. "
            "Use the provided tool results to answer the user's question. "
            "These tools contain simulated financial data for learning. "
            "Do not invent additional information."
        )
    },
    {
        "role": "user",
        "content": "What is the IPO price of ABC company?"
    }
]
response = ollama.chat(
    model = "llama3.2",
    messages =messages,
    tools=[get_ipo_price,get_eps]
)
messages.append(response.message)

tools = {
    "get_ipo_price": get_ipo_price,
    "get_eps":get_eps
}
for tool in response.message.tool_calls:
    function_name = tool.function.name
    print("function selected:",function_name)
    argument = tool.function.arguments
    print("arguments:" ,argument)
    function = tools[function_name]
    result = function(**argument)
    print("result",result)
    messages.append({
        "role":"tool",
        "tool_name":function_name,
        "content":str(result)
        })

final_resp = ollama.chat(
    model = "llama3.2",
    messages = messages
)

print("\nfinal answer")
print(final_resp.message.content)
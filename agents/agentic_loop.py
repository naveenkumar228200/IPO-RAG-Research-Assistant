import ollama


def get_ipo_price(company: str) -> float:
    """Get the simulated IPO price per share for a company."""
    return 200.0


def get_eps(company: str) -> float:
    """Get the simulated earnings per share for a company."""
    return 10.0


def calculate_pe_ratio(price: float, eps: float) -> str:
    """Calculate P/E using numeric price and EPS values."""
    if eps == 0:
        return "Cannot calculate P/E ratio using zero EPS."

    return str(price / eps)


tool = {
    "get_ipo_price": get_ipo_price,
    "get_eps": get_eps,
    "calculate_pe_ratio": calculate_pe_ratio
}

messages = [
    {
        "role": "system",
        "content": """
        You are an IPO research assistant.

        Follow these rules:
        1. Use the available tools to answer questions.
        2. First obtain the IPO price using get_ipo_price.
        3. Then obtain EPS using get_eps.
        4. Wait for both tool results.
        5. Use the numerical results to call calculate_pe_ratio.
        6. Never pass function names as numerical arguments.
        7. Do not invent values.
        8. All tool data is simulated.
        """
    },
    {
        "role": "user",
        "content": "Calculate the P/E ratio of ABC Company."
    }
]

for step in range(5):
    print(f"\nAgent step: {step + 1}")

    response = ollama.chat(
        model="llama3.2",
        messages=messages,
        tools=[
            get_ipo_price,
            get_eps,
            calculate_pe_ratio
        ]
    )

    messages.append(response.message)

    if not response.message.tool_calls:
        print("\nFinal answer:")
        print(response.message.content)
        break

    for t in response.message.tool_calls:
        function_name = t.function.name
        argument = t.function.arguments

        print("Function selected:", function_name)
        print("Arguments:", argument)

        function = tool[function_name]

        try:
            if function_name == "calculate_pe_ratio":
                price = argument.get("price")
                eps = argument.get("eps")

                if type(price) not in (int, float) or type(eps) not in (int, float):
                    raise ValueError(
                        "Price and EPS must be numbers. "
                        "Use the values from the previous tool results."
                    )

            result = function(**argument)

        except (TypeError, ValueError) as e:
            result = f"Tool execution failed: {e}"

        print("Result:", result)

        messages.append({
            "role": "tool",
            "tool_name": function_name,
            "content": str(result)
        })

else:
    print("Maximum agent steps reached.")
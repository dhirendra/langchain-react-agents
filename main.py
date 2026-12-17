from dotenv import load_dotenv
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

# load environment variables from .env file
load_dotenv()

# Define a calculator tool
@tool
def calculate_discount(price: float, discount_percentage: float) -> dict:
    """Calculate the discounted price and final price."""
    
    discount = price * discount_percentage / 100
    final_price = price - discount
    return {
        "original_price": price,
        "discount_amount": round(discount, 2),
        "final_price": round(final_price, 2)
    }

# Initialize the ChatOpenAI model with GPT-4o
model = ChatOpenAI(model_name="gpt-6-luna", temperature=1)

# Create an agent with the calculator tool
agent = create_agent(
    model=model,
    tools=[calculate_discount],
    #agent_name="DiscountCalculatorAgent",
    #agent_description="An agent that calculates discounted prices based on original price and discount percentage."
    system_prompt=(
        "You are a helpful calculator assistant."
        "Always use the `calculate_discount` tool"
        "when calculating discounted prices."
    ),
)

# Execute the agent with a sample input
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "A laptop cost $840."
                    "Calculate a 25% discount and tell me "
                    "the final price."
                ),                
            }
        ]
    }
)

# Print the result
print("\nAgent response:")
print(result["messages"][-1].content)



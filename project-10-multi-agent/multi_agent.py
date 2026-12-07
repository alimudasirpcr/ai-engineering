import dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

dotenv.load_dotenv()


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
)


def fruit_info(fruit: str) -> str:
    """Get information about a fruit."""
    info = {
        "tomato": "Botanically a fruit: it develops from the ovary of a flower.",
        "apple": "A crisp fruit from the apple tree, rich in fiber.",
    }
    return info.get(fruit.lower(), "No specific information found.")


def veg_info(vegetable: str) -> str:
    """Get information about a vegetable."""
    info = {
        "carrot": "A root vegetable, rich in beta-carotene.",
        "potato": "A starchy tuber from the potato plant.",
    }
    return info.get(vegetable.lower(), "No specific information found.")


fruit_agent = create_agent(
    model=llm,
    tools=[fruit_info],
    system_prompt="You are a fruit expert. Respond in one sentence.",
)
veg_agent = create_agent(
    model=llm,
    tools=[veg_info],
    system_prompt="You are a vegetable expert. Respond in one sentence.",
)


def ask_fruit_expert(question: str) -> str:
    """Ask the fruit expert. Use for all fruit questions."""
    response = fruit_agent.invoke(
        {"messages": [{"role": "user", "content": question}]}
    )
    return response["messages"][-1].content


def ask_veg_expert(question: str) -> str:
    """Ask the veggie expert. Use for all vegetable questions."""
    response = veg_agent.invoke(
        {"messages": [{"role": "user", "content": question}]}
    )
    return response["messages"][-1].content


main_agent = create_agent(
    model=llm,
    tools=[ask_fruit_expert, ask_veg_expert],
    system_prompt=(
        "You have two experts: ask_fruit_expert and ask_veg_expert. "
        "Always delegate questions to the appropriate expert."
    ),
)

result = main_agent.invoke(
    {"messages": [{"role": "user", "content": "Is a tomato a fruit?"}]}
)
print(result["messages"][-1].content)

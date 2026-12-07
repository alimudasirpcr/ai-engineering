import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_tavily import TavilySearch

dotenv.load_dotenv()


@tool
def get_weather(city: str) -> dict:
    """Get the current weather for a city.

    Args:
        city: The name of the city.
    """
    print("called")
    return {"city": city, "weather": "Sunny, 22°C"}


search_tool = TavilySearch(max_results=1)


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.5,
        )
        self.llm_with_tools = self.llm.bind_tools([get_weather])
        self.messages = [SystemMessage("Use the provided tools whenever needed.")]
        self.agent = create_agent(
            model=self.llm,
            tools=[get_weather, search_tool],
        )

    def chat_loop(self):
        while True:
            user_input = input("Type q to quit: ").strip().lower()
            if user_input == "q":
                print("Good luck")
                break
            self.messages.append(HumanMessage(user_input))
            response = self.agent.invoke({"messages": self.messages})
            self.messages.append(response["messages"][-1])
            print(response["messages"][-1].content)


def main():
    agent = Agent()
    agent.chat_loop()


if __name__ == "__main__":
    main()

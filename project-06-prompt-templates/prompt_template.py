import dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from pydantic import BaseModel, Field

dotenv.load_dotenv()

history = [
    HumanMessage("I am tired"),
    AIMessage("<<<Ich bin müde>>>"),
    HumanMessage("I hate you"),
    AIMessage("<<<Ich hasse dich>>>"),
]

text = """Elon Reeve Musk (born June 28, 1971) is a businessman.
He leads Tesla and SpaceX, and is among the richest people in the world,
with a net worth estimated at over $400 billion."""


class User(BaseModel):
    name: str = Field(description="The name of the user.")
    age: int = Field(description="The age of the user.")
    companies: list[str] = Field(description="The companies associated with the user.")
    net_worth: str = Field(description="The net worth of the user.")


class Chatbot:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.1,
        )

    def chat(self):
        structured_llm = self.llm.with_structured_output(User, method="json_schema")
        response = structured_llm.invoke(text)
        print(response)


def main():
    bot = Chatbot()
    bot.chat()


if __name__ == "__main__":
    main()

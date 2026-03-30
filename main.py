from typing import TypedDict, List, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
import os

load_dotenv(override=True)


class AgentState(TypedDict):
    messages: List[Union[HumanMessage, AIMessage]]


llm = ChatOpenAI(model="gpt-4o-mini")


def process(state: AgentState) -> AgentState:
    """This node will solve the request you input"""
    response = llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content=response.content))
    print(f"\nAI : {response.content}")
    print("CURRENT STATE: ", state["messages"])

    return state


graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

app = graph.compile()
app.get_graph().draw_mermaid_png(output_file_path="graph.png")


def load_conversation_history() -> []:
    saved_conversation_history = []

    if not os.path.exists("logging.txt"):
        return saved_conversation_history

    with open("logging.txt", "r") as file:
        for line in file:
            if line.strip().startswith("You"):
                saved_conversation_history.append(HumanMessage(content=line.strip()))
            elif line.strip().startswith("AI"):
                saved_conversation_history.append(AIMessage(content=line.strip()))

    return saved_conversation_history


def main():
    conversation_history = load_conversation_history()
    user_input = input("What is your question to the bot? (Type exit to exit : ")

    while user_input != "exit":
        conversation_history.append(HumanMessage(content=user_input))
        result = app.invoke({"messages": conversation_history})
        conversation_history = result["messages"]
        user_input = input("What is your question to the bot? (Type exit to exit : ")

    with open("logging.txt", "w") as file:
        file.write("Your Conversational Log:\n")

        for message in conversation_history:
            if isinstance(message, HumanMessage):
                file.write(f"You: {message.content}\n")
            elif isinstance(message, AIMessage):
                file.write(f"AI: {message.content}\n")
        file.write("End of conversation")

    print("Conversation saved to logging.txt")


if __name__ == "__main__":
    main()

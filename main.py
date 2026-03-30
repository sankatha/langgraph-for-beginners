from typing import TypedDict, List
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv(override=True)


class AgentState(TypedDict):
    messages: List[HumanMessage]


llm = ChatOpenAI(model="gpt-4o-mini")


def process(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    print(f"\nAI : {response.content}")
    return state


graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

app = graph.compile()
app.get_graph().draw_mermaid_png(output_file_path="graph.png")


def main():
    user_input = input("What is your question to the bot? (Type exit to exit : ")

    while user_input != "exit":
        app.invoke({"messages": [HumanMessage(content=user_input)]})
        user_input = input("What is your question to the bot? (Type exit to exit : ")


if __name__ == "__main__":
    main()

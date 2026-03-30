from typing import TypedDict, List, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv(override=True)


class AgentState(TypedDict):
    messages: List[Union[HumanMessage, AIMessage]]


llm = ChatOpenAI(model="gpt-4o-mini")


def process(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content=response.content))
    print(f"\nAI : {response.content}")
    return state


graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

app = graph.compile()
app.get_graph().draw_mermaid_png(output_file_path="graph.png")


def main():
    conversation_history = []
    user_input = input("What is your question to the bot? (Type exit to exit : ")

    while user_input != "exit":
        conversation_history.append(HumanMessage(content=user_input))
        result = app.invoke({"messages": conversation_history})
        conversation_history = result["messages"]
        user_input = input("What is your question to the bot? (Type exit to exit : ")


if __name__ == "__main__":
    main()
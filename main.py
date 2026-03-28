from typing import TypedDict
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name: str


def greet_node(state: AgentState) -> AgentState:
    """Function that greets the user"""
    state["name"] = state["name"] + " you're doing a great job learning LangGraph"
    return state


graph = StateGraph(AgentState)
graph.add_node("greet", greet_node)
graph.set_entry_point("greet")
graph.set_finish_point("greet")

app = graph.compile()
print(app.get_graph().draw_ascii())


def main():
    print("Hello from langgraph-for-beginners!")
    print("===================================")
    result = app.invoke({"name": "Bob"})
    print(result["name"])


if __name__ == "__main__":
    main()

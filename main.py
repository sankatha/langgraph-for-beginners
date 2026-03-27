from typing import Dict, TypedDict

# Framework that helps you design and manage the flow of the tasks in your application
from langgraph.graph import StateGraph


# We now create AgentState - shared data structure that keeps track of information as your application runs.
class AgentState(TypedDict):
    message: str


def greeting_node(state: AgentState) -> AgentState:
    """Simply saying hi to the user"""
    state["message"] = "Hi " + state["message"] + " how are you doing?"
    return state


graph = StateGraph(AgentState)
graph.add_node("greeter", greeting_node)

graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()


def main():
    print("Hello from langgraph-for-beginners!")
    print("===================================\n")
    result = app.invoke({"message": "San"})
    print(result["message"])


if __name__ == "__main__":
    main()

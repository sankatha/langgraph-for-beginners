from typing import List, TypedDict
from langgraph.graph import StateGraph, START, END
import random


class AgentState(TypedDict):
    name: str
    number: List[int]
    counter: int


def greeting_node(state: AgentState) -> AgentState:
    """ Greeting Node that greets the user """
    state["name"] = f"Hi there, {state["name"]}"
    state["counter"] = 0
    return state


def random_node(state: AgentState) -> AgentState:
    """ Generate random numbers from 0 to 10 """
    state["number"].append(random.randint(1, 10))
    state["counter"] += 1
    return state


def should_continue(state: AgentState) -> AgentState:
    """ Method that decode what to do next """
    if state["counter"] < 5:
        print("ENTERING LOOP", state["counter"])
        return "loop" # Continue looping
    else:
        return "exit"  # Exit the loop


graph = StateGraph(AgentState)

graph.add_node("greeting", greeting_node)
graph.add_node("random", random_node)

graph.add_edge(START, "greeting")
graph.add_edge("greeting", "random")
graph.add_conditional_edges(
    "random",
    should_continue,
    {
        "loop": "random",
        "exit": END
    }
)

app = graph.compile()
print(app.get_graph().draw_mermaid_png(output_file_path="graph.png"))


def main():
    initial_state = AgentState(name="Bob", counter=-1, number=[])
    result = app.invoke(initial_state)
    print(result)


if __name__ == "__main__":
    main()

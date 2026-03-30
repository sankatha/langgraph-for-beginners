from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class AgentState(TypedDict):
    number1: int
    number2: int
    number3: int
    number4: int
    operation1: str
    operation2: str
    finalNumber1: int
    finalNumber2: int

def add_node1(state: AgentState) -> AgentState:
    """" Addition operation node 1 """
    state["finalNumber1"] = state["number1"] + state["number2"]
    return state


def add_node2(state: AgentState) -> AgentState:
    """" Addition operation node 2 """
    state["finalNumber2"] = state["finalNumber1"] + state["number1"] + state["number2"]
    return state

def subtract_node1(state: AgentState) -> AgentState:
    """" Addition operation node 1 """
    state["finalNumber1"] = state["number1"] - state["number1"]
    return state


def subtract_node2(state: AgentState) -> AgentState:
    """" Addition operation node 2 """
    state["finalNumber2"] = state["finalNumber1"] - state["number2"] - state["number2"]
    return state


def router_processor_1(state: AgentState) -> AgentState:
    """" Router processor 1"""
    if state["operation1"] == "+":
        return "addition_operation1"
    elif state["operation1"] == "-":
        return "subtraction_operation1"

def router_processor_2(state: AgentState) -> AgentState:
    """" Router processor 2 """
    if state["operation2"] == "+":
        return "addition_operation2"
    elif state["operation2"] == "-":
        return "subtraction_operation2"


graph = StateGraph(AgentState)
graph.add_node("router_1", lambda state: state)
graph.add_node("router_2", lambda state: state)
graph.add_node("add_node", add_node1)
graph.add_node("subtract_node", subtract_node1)
graph.add_node("add_node2", add_node2)
graph.add_node("subtract_node2", subtract_node2)

graph.add_edge(START, "router_1")
graph.add_conditional_edges(
    "router_1",
    router_processor_1,
    {
        "addition_operation1": "add_node",
        "subtraction_operation1": "subtract_node",
    }
)
graph.add_edge("add_node", "router_2")
graph.add_edge("subtract_node", "router_2")

graph.add_conditional_edges(
    "router_2",
    router_processor_2,
    {
        "addition_operation2": "add_node2",
        "subtraction_operation2": "subtract_node2",
    }
)

graph.add_edge("add_node2", END)
graph.add_edge("subtract_node2", END)

app = graph.compile()
print(app.get_graph().draw_ascii())

def main():
    initial_state = AgentState(number1 = 10, operation1="+", number2 = 5, number3 = 7, number4=2, operation2="+", finalNumber1= 0, finalNumber2 = 0)
    result = app.invoke(initial_state)
    print(result)


if __name__ == "__main__":
    main()

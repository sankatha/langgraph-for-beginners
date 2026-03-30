from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    number1: int
    number2: int
    operation: str
    finalAnswer: int


def addition_operation_node(state: AgentState) -> AgentState:
    """Node that performs the addition operation"""
    state["finalAnswer"] = state["number1"] + state["number2"]
    return state


def subtract_operation_node(state: AgentState) -> AgentState:
    """Node that performs the addition operation"""
    state["finalAnswer"] = state["number1"] - state["number2"]
    return state


def decide_next_operation(state: AgentState) -> AgentState:
    if state["operation"].strip() == "+":
        return "addition_operation"
    elif state["operation"].strip() == "-":
        return "subtraction_operation"


graph = StateGraph(AgentState)
graph.add_node("router", lambda state: state)  # Passthrough Lamda function because we don't change the state in router
graph.add_node("addition", addition_operation_node)
graph.add_node("subtraction", subtract_operation_node)

graph.add_edge(START, "router")
graph.add_conditional_edges(
    "router",
    decide_next_operation,
    {
        "addition_operation": "addition",
        "subtraction_operation": "subtraction",
    }
)
graph.add_edge("addition", END)
graph.add_edge("subtraction", END)

app = graph.compile()
app.get_graph().draw_mermaid_png(output_file_path="conditional_edge_graph.png")


def main():
    result = app.invoke({"number1": 10, "number2": 25, "operation": "-"})
    print(f"{result['number1']} {result['operation']} {result['number2']} = {result['finalAnswer']}")


if __name__ == "__main__":
    main()

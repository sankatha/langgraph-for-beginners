from typing import TypedDict, List
import math
from langgraph.graph import StateGraph


PROCESSOR_NODE = "processor"


class AgentState(TypedDict):
    name: str
    operation: str
    values: List[int]
    result: str


def processor_node(state: AgentState) -> AgentState:
    """Operation that adds or multiplies given values"""

    if state["operation"].strip() == "*":
        state["result"] = f"Hi {state["name"]}, your answer is {math.prod(state["values"])}"
    elif state["operation"].strip() == "+":
        state["result"] = f"Hi {state["name"]}, your answer is {sum(state["values"])}"
    else:
        state["result"] = f"Hi {state["name"]}. You passed in an incorrect operation. Should be either + or *"

    return state


graph = StateGraph(AgentState)
graph.add_node(PROCESSOR_NODE, processor_node)
graph.set_entry_point(PROCESSOR_NODE)
graph.set_finish_point(PROCESSOR_NODE)

app = graph.compile()
print(app.get_graph().draw_ascii())


def main():
    answer = app.invoke({"name": "Jack Sparrow", "operation": "*", "values": [1,2,3,4]})
    print(answer["result"])


if __name__ == "__main__":
    main()

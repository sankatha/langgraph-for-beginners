from typing import TypedDict, List
from langgraph.graph import StateGraph

PROCESSOR_NODE = "processor"


class AgentState(TypedDict):
    values: list[int]
    name: str
    result: str


def processor_node(state: AgentState) -> AgentState:
    """Processor node that add the sum of the values"""
    state["result"] = f"Hello {state["name"]}. Your sum is {sum(state["values"])}"
    return state


graph = StateGraph(AgentState)
graph.add_node(PROCESSOR_NODE, processor_node)
graph.set_entry_point(PROCESSOR_NODE)
graph.set_finish_point(PROCESSOR_NODE)

app = graph.compile()
print(app.get_graph().draw_ascii())


def main():
    results = app.invoke({"values": [1,2,3,4], "name": "Bob"})
    print(results["result"])


if __name__ == "__main__":
    main()

from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage  # The foundation class for all message types in LangGraph
from langchain_core.messages import ToolMessage  # Passes daya back to the LLM after it calls a tool
from langchain_core.messages import SystemMessage  # Message for providing instructions to the LLM
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

load_dotenv(override=True)


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]


@tool
def add(a: int, b: int) -> int:
    """ This is an addition function that adds(+) two numbers together"""
    return a + b


@tool
def subtract(a: int, b: int) -> int:
    """ This is a subtract function that subtract(-) two numbers together"""
    return a - b


@tool
def multiply(a: int, b: int) -> int:
    """ This is a multiply function that multiply(*) two numbers together"""
    return a * b


tools = [add, subtract, multiply]

model = ChatOpenAI(model="gpt-4o-mini").bind_tools(tools)


def model_call(state: AgentState) -> AgentState:
    system_prompt = SystemMessage(
        content="You are my AI assistant, please answer my query to the best of your ability."
    )
    response = model.invoke([system_prompt] + state["messages"])
    return {"messages": [response]}


def should_continue(state: AgentState):
    messages = state["messages"]
    last_message = messages[-1]

    if not last_message.tool_calls:
        return "end"
    else:
        return "continue"


tool_node = ToolNode(tools=tools)

graph = StateGraph(AgentState)
graph.add_node("our_agent", model_call)
graph.add_node("tools", tool_node)

graph.set_entry_point("our_agent")
graph.add_conditional_edges(
    "our_agent",
    should_continue,
    {
        "continue": "tools",
        "end": END
    }
)

graph.add_edge("tools", "our_agent")
app = graph.compile()
app.get_graph().draw_mermaid_png(output_file_path="graph.png")


def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        if isinstance(message, tuple):
            print(message)
        else:
            message.pretty_print()


def main():
    inputs = {"messages": [("user", "Add 40 + 12 then multiply the number by 5. Subtract 2 from the answer.Also tell me a math joke.")]}
    print_stream(app.stream(inputs, stream_mode="values"))


if __name__ == "__main__":
    main()

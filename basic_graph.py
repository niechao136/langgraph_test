from langgraph.graph import StateGraph, START, END
from model_config import State, llm


def chatbot(state: State):
    return {
        "messages": [llm.invoke(state["messages"])]
    }


graph_builder = StateGraph(State) # type: ignore
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)
graph = graph_builder.compile()


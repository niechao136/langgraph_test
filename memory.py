from langgraph.checkpoint.memory import InMemorySaver
from tools_graph import graph_builder


memory = InMemorySaver()
graph = graph_builder.compile(checkpointer=memory)

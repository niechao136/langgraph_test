from langgraph.types import Command
# from basic_graph import graph
# from tools_graph import graph
from memory import graph


config = {"configurable": {"thread_id": "1"}}


def stream_graph_updates(content: str):
    for event in graph.stream(input={"messages": [("user", content)]}, config=config, stream_mode="values"):  # 简化写法
        for value in event.values():
            message = value[-1]
            if message.type == "ai":
                if message.content:
                    print("Assistant:", message.content)
                if hasattr(message, "tool_calls") and message.tool_calls:
                    print("Assistant called tool(s):", message.tool_calls)
            elif message.type == "tool":
                print("Tool call result:", message.content)


def stream_resume(cmd: Command):
    """继续执行被中断的图"""
    events = graph.stream(cmd, config, stream_mode="values")
    for event in events:
        for value in event.values():
            message = value[-1]
            if message.type == "ai" and message.content:
                print("Assistant:", message.content)
            elif message.type == "tool":
                print("Tool call result:", message.content)


while True:
    try:
        snapshot = graph.get_state(config)
        user_input = input("[Human input]: " if snapshot.next and snapshot.next[0] == "tools" else "User: ")
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
        if snapshot.next and snapshot.next[0] == "tools":
            resume_cmd = Command(resume={"data": user_input})
            stream_resume(resume_cmd)
        else:
            stream_graph_updates(user_input)
    except:
        # fallback if input() is not available
        # user_input = "What do you know about LangGraph?"
        # print("User: " + user_input)
        # stream_graph_updates(user_input)
        break

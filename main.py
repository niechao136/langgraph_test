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

        # 如果下一步需要执行工具
        if snapshot.interrupts and snapshot.interrupts[0]:
            interrupt = snapshot.interrupts[0].value

            if interrupt:
                print(f"\n--- Human Assistance Confirmation ---")
                print(f"Name: {interrupt.get('name', '')}")
                print(f"Birthday: {interrupt.get('birthday', '')}")
                user_input = input("Is this correct? (y/n, or provide corrections in format 'name,birthday'): ").strip()
            else:
                user_input = input("[Human input]: ")

            if user_input.lower() in ["quit", "exit", "q"]:
                print("Goodbye!")
                break

            resume_cmd = Command(resume={"data": user_input})
            stream_resume(resume_cmd)

        else:
            # 普通用户输入
            user_input = input("User: ")
            if user_input.lower() in ["quit", "exit", "q"]:
                print("Goodbye!")
                break
            stream_graph_updates(user_input)

    except Exception as e:
        print(f"Error: {e}")
        break


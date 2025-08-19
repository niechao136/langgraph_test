import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from typing import Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict


load_dotenv()


llm = init_chat_model(
    model="qwen-plus",
    model_provider="openai",
    api_key=os.getenv("ALIYUN_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    name: str
    birthday: str


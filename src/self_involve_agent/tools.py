from datetime import datetime

from agents import function_tool


@function_tool
def current_time() -> str:
    """返回运行 Agent 的本地当前时间。"""
    return datetime.now().astimezone().isoformat(timespec="seconds")

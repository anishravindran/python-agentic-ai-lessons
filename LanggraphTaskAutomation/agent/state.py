from typing import TypedDict


class AgentState(TypedDict):
    user_input: str
    task: str
    clean_input: str
    output: str

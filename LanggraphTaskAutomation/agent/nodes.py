import json
from LanggraphTaskAutomation.config import client
from LanggraphTaskAutomation.agent.state import AgentState
from LanggraphTaskAutomation.tools.maths import calculate
from LanggraphTaskAutomation.tools.text import summarize, uppercase

TOOLS = {
    "summarize": summarize,
    "calculate": calculate,
    "uppercase": uppercase
}


def decide_and_extract(state: AgentState):
    prompt = f"""
       Extract:
       task (summarize / calculate / uppercase)
       clean_input

       Return JSON:
       {{
        "task": "calculate",
        "clean_input": "10 + 5"
       }}

       Input: {state['user_input']}
       """
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        result = json.loads(response.choices[0].message.content)
    except:
        result = {"task": "unknown", "clean_input": state["user_input"]}

    return {
        **state,
        "task": result["task"],
        "clean_input": result["clean_input"]
    }


def tool_node(state: AgentState):
    task = state["task"]

    if task in TOOLS:
        output = TOOLS[task](state["clean_input"])
    else:
        output = "Unknown task"

    return {
        **state,
        "output": output
    }
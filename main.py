# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import helper
from TaskAutomation.agent import decide_task
from TaskAutomation.tools import calculate, summarize, uppercase
from LanggraphTaskAutomation.agent.graph import app


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
    print(type(20.8))
    print(f'Weeks  in years {365 / 7:.0f}')


def add(a, b):
    print(f'Sum is {a + b}')


def task_automation(user_input):
    output = decide_task(user_input)
    tools = {
        "summarize": summarize,
        "calculate": calculate,
        "uppercase": uppercase
    }
    task = output["task"]
    clean_input = output["input"]
    if task in tools:
        return tools[task](clean_input)
    else:
        return "Sorry, I don't understand."


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print('Hello World')
    print_hi('PyCharm')
    add(5, 10)
    helper.subtract(10, 5)
    helper.llm_tool()
    # calling a automation tool
    user_input = input("Enter task: ")
    result = task_automation(user_input)
    print(f"Output : {result}")

    # calling task automation using langgraph
    user_input = input("Enter task: ")

    result = app.invoke({
        "user_input": user_input
    })
    print("Output using langgraph:", result["output"])

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

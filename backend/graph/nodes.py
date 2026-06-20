from graph.state import GraphState
from tools.review_tool import review_tool
from graph.tool_registry import TOOL_MAP
from graph.analyzer import analyze_code

def analyze_node(state: GraphState):
    print("Analyzing code...")
    return state


def decide_node(state):

    try:
        result = analyze_code(
            state["language"],
            state["code"]
        )

        tools = result["tools"]
        print("SELECTED TOOLS:", tools)

    except Exception as e:
        print("ANALYZER FAILED:", e)
        tools = ["review"]

    return {
        **state,
        "selected_tools": tools
    }


def execute_node(state):

    results = {}

    language = state["language"]
    code = state["code"]

    for tool_name in state["selected_tools"]:

        tool_function = TOOL_MAP[tool_name]

        results[tool_name] = tool_function(
            language,
            code
        )

    return {
        **state,
        "tool_results": results
    }

def combine_node(state):

    report = {
        "tools_used": state["selected_tools"],
        "results": state["tool_results"]
    }

    return {
        **state,
        "final_report": report
    }
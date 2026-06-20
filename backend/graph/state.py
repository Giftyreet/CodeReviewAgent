from typing import TypedDict

class GraphState(TypedDict):
    language: str
    code: str
    selected_tools: list
    tool_results: dict
    final_report: str
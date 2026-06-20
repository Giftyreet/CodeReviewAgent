from graph.workflow import graph

result = graph.invoke({
    "code": "print('hello')",
    "selected_tools": [],
    "tool_results": {},
    "final_report": ""
})

print(result)
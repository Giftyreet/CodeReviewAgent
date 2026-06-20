from tools.review_tool import review_tool
from tools.security_tool import security_tool
from tools.testing_tool import testing_tool
from tools.documentation_tool import documentation_tool
from tools.complexity_tool import complexity_tool

def run_review_pipeline(language, code):

    review_result = review_tool(language, code)
    security_result = security_tool(language, code)
    testing_result = testing_tool(language, code)
    documentation_result = documentation_tool(language, code)
    complexity_result = complexity_tool(code)

    return {
        "review": review_result,
        "security": security_result,
        "testing": testing_result,
        "documentation": documentation_result,
        "complexity": complexity_result
    }
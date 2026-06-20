from tools.review_tool import review_tool

def mock_review(language, code):
    return {
        "type": "review",
        "message": "Mock review completed"
    }


def mock_security(language, code):
    return {
        "type": "security",
        "message": "Mock security scan completed"
    }


def mock_testing(language, code):
    return {
        "type": "testing",
        "message": "Mock test generation completed"
    }


def mock_documentation(language, code):
    return {
        "type": "documentation",
        "message": "Mock documentation completed"
    }


def mock_complexity(language, code):
    return {
        "type": "complexity",
        "message": "Mock complexity analysis completed"
    }


TOOL_MAP = {
    "review": mock_review,
    "security": mock_security,
    "testing": mock_testing,
    "documentation": mock_documentation,
    "complexity": mock_complexity
}
def get_complexity_prompt(language: str, code: str):

    return f"""
You are a software architect.

Analyze this {language} code.

Provide:

1. Estimated cyclomatic complexity
2. Complexity level (Low, Medium, High)
3. Most complex functions
4. Refactoring suggestions

Code:

{code}
"""
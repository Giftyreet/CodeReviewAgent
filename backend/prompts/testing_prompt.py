def get_testing_prompt(language: str, code: str):

    return f"""
You are a senior QA engineer.

Analyze this {language} code.

Generate:

1. Happy path test cases
2. Edge case test cases
3. Invalid input test cases
4. Boundary test cases

For each test case include:
- Test Name
- Input
- Expected Output

Code:

{code}
"""
def get_documentation_prompt(language: str, code: str):

    return f"""
You are a technical writer.

Generate documentation for this {language} code.

Include:

1. Purpose
2. Inputs
3. Outputs
4. Main Logic
5. Example Usage

Code:

{code}
"""
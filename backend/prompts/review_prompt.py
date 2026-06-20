def get_review_prompt(language, code):

    return f"""
Review this {language} code.

Check:

1. Code smells
2. Naming conventions
3. Readability
4. Best practices

Code:

{code}
"""
def get_security_prompt(language: str, code: str):

    return f"""
You are a security engineer.

Analyze this {language} code.

Find:
1. Security vulnerabilities
2. Hardcoded secrets
3. SQL injection risks
4. Unsafe input handling
5. Authentication issues

Code:

{code}
"""
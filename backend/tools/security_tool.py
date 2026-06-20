from services.gemini_service import call_gemini
from prompts.security_prompt import get_security_prompt


def security_tool(language: str, code: str):

    prompt = get_security_prompt(language, code)

    result = call_gemini(prompt)

    return {
        "tool": "security",
        "result": result
    }
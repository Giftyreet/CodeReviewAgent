from services.gemini_service import call_gemini
from prompts.complexity_prompt import get_complexity_prompt


def complexity_tool(language: str, code: str):

    print("Running Complexity Tool")

    prompt = get_complexity_prompt(language, code)

    result = call_gemini(prompt)

    return {
        "tool": "complexity",
        "result": result
    }
from services.gemini_service import call_gemini
from prompts.documentation_prompt import get_documentation_prompt


def documentation_tool(language: str, code: str):

    print("Running Documentation Tool")

    prompt = get_documentation_prompt(language, code)

    result = call_gemini(prompt)

    return {
        "tool": "documentation",
        "result": result
    }
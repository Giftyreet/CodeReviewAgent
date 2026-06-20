# tools/testing_tool.py

from services.gemini_service import call_gemini
from prompts.testing_prompt import get_testing_prompt


def testing_tool(language: str, code: str):

    prompt = get_testing_prompt(language, code)

    result = call_gemini(prompt)

    return {
        "tool": "testing",
        "result": result
    }
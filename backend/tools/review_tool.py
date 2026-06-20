# app/tools/review_tool.py

from services.gemini_service import call_gemini
from prompts.review_prompt import get_review_prompt


def review_tool(language: str, code: str):

    prompt = get_review_prompt(language, code)

    result = call_gemini(prompt)

    return {
        "tool": "review",
        "result": result
    }
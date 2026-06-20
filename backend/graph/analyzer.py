import json
import re
from services.gemini_service import call_gemini

def analyze_code(language, code):

    prompt = f"""
You are an expert software architect responsible for routing code analysis tasks.

Available tools:

- review
- security
- testing
- documentation
- complexity

Your task is to determine which tools would provide meaningful value.

Select only tools that provide clear value.
Avoid unnecessary tools.
Simple code may require only review.
Complex code may require multiple tools.

Return ONLY valid JSON.

Example:
{{"tools":["review"]}}

Example:
{{"tools":["review","security"]}}

Language:
{language}

Code:
{code}
"""

    response = call_gemini(prompt)
    print("RAW ANALYZER RESPONSE:")
    print(response)

    match = re.search(r'\{.*\}', response, re.DOTALL)

    if not match:
        raise ValueError("No JSON found in Gemini response")

    return json.loads(match.group())
import json
from llm_client import ask_llm


def extract_json_text(raw: str) -> str:
    raw = raw.strip()

    if raw.startswith("```json"):
        raw = raw[7:]
    elif raw.startswith("```"):
        raw = raw[3:]

    if raw.endswith("```"):
        raw = raw[:-3]

    return raw.strip()


def generate_plan(user_input: str):
    system_prompt = """
You are a planning engine.

Return JSON only.

Format:
{
  "goal": "string",
  "tasks": [
    {
      "time": "string",
      "activity": "string"
    }
  ]
}
"""

    user_prompt = f"""
{user_input}

조건:
- 현실적인 일정으로 작성
- 너무 빡빡하지 않게 작성
- 최소 1번은 쉬는 시간 또는 여유 시간을 포함
- citation, reference marker, bracket number like [1], [2]를 포함하지 말 것
- 반드시 지정한 JSON 형식만 출력
- markdown code block 금지
"""

    raw = ask_llm(system_prompt, user_prompt)

    print("\n[DEBUG] Raw LLM response:")
    print(raw)
    print()

    try:
        cleaned = extract_json_text(raw)
        return json.loads(cleaned)
    except:
        return {
            "goal": user_input,
            "tasks": [
                {"time": "09:00-10:00", "activity": "fallback"}
            ],
        }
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
- 하루 일정은 반드시 9~10개의 활동으로 구성할 것
- 최소 1번은 쉬는 시간 또는 여유 시간을 포함할 것
- 단순 산책, 식사만 반복하지 말 것
- 체험, 관람, 방문 등 명확한 목적이 있는 핵심 활동을 최소 1개 이상 포함할 것
- 활동 간 이동 시간과 동선을 고려할 것
- 각 활동은 서로 다른 성격(카페, 문화, 체험 등)을 가지도록 구성할 것
- 시간은 반드시 연속되게 구성하고 겹치지 않도록 할 것
- 마지막 일정은 마무리 또는 귀가로 자연스럽게 끝낼 것

출력 조건:
- 반드시 지정한 JSON 형식만 출력
- citation, reference marker, bracket number like [1], [2]를 포함하지 말 것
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
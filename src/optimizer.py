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


def improve_plan(plan: dict, issues: list):
    system_prompt = """
You are a schedule optimizer.

You MUST rewrite the plan to fix problems.
Do NOT reuse the original plan as-is.
Create a NEW simplified plan.

Return JSON only.
Do not use markdown.
Do not wrap the JSON in code fences.
"""

    user_prompt = f"""
현재 계획:
{json.dumps(plan, ensure_ascii=False, indent=2)}

문제:
{json.dumps(issues, ensure_ascii=False)}

반드시 아래 규칙을 지켜 수정해라:

- 전체 일정 개수를 줄이되 너무 과하게 줄이지 말 것
- 하루 일정은 반드시 5~6개로 유지할 것
- 오전 / 점심 / 오후 정도로만 뭉뚱그리지 말 것
- 비슷한 활동은 합치되, 세부 학습 흐름은 유지할 것
- 휴식은 하루 1~2개 포함할 것
- 각 날짜마다 실행 가능한 균형 잡힌 계획으로 만들 것
- JSON만 출력

출력 형식:
{{
  "goal": "string",
  "tasks": [
    {{
      "time": "string",
      "activity": "string"
    }}
  ]
}}
"""

    raw = ask_llm(system_prompt, user_prompt)

    print("\n[DEBUG] Optimizer raw:")
    print(raw)
    print()

    try:
        cleaned = extract_json_text(raw)
        improved_plan = json.loads(cleaned)

        if not isinstance(improved_plan, dict):
            return plan

        if "goal" not in improved_plan or "tasks" not in improved_plan:
            return plan

        if not isinstance(improved_plan["tasks"], list):
            return plan

        return improved_plan

    except:
        return plan
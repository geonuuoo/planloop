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

- 전체 일정 개수를 조정하되 너무 과하게 줄이거나 늘리지 말 것
- 하루 일정은 기본적으로 9~10개를 유지할 것
- 단, 사용자가 휴식 포함/여유롭게/이동 최소화를 요청한 경우에는 휴식과 현실성을 우선할 것
- 오전 / 점심 / 오후 정도로만 뭉뚱그리지 말고 구체적인 시간대 또는 실행 단위를 유지할 것
- 비슷한 활동은 합치되, 핵심 흐름은 유지할 것
- 휴식 또는 여유 활동은 하루 1~2개 포함할 것
- 각 날짜마다 실행 가능한 균형 잡힌 계획으로 만들 것
- Evaluator가 지적한 문제를 반드시 실제 계획에 반영할 것
- 단순히 표현만 바꾸지 말 것
- 일정 수, 휴식, 이동 거리, 구체성 중 최소 1가지를 구조적으로 개선할 것
- 기존 계획보다 나빠지는 수정은 하지 말 것

- 필요한 경우 일부 활동을 삭제하거나 새로운 활동을 추가하여 구조를 재구성해도 된다.
- 동일한 유형의 문제를 반복해서 남기지 말고, 이전 문제를 실제로 해결하는 방향으로 수정할 것

- Evaluator가 "구체성이 부족하다"고 지적한 경우, 활동 개수를 무작정 늘리지 말고 각 activity 안에 구체적인 행동을 추가하라.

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
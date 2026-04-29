from llm_client import ask_llm
import json


def speak_planner(goal: str, plan: dict):
    system_prompt = """
You are the Planner agent.

반드시 한국어로만 답변해라.

Explain briefly what kind of plan you created.

Keep it short (1~2 sentences).
"""

    user_prompt = f"""
Goal:
{goal}

Plan:
{json.dumps(plan, ensure_ascii=False, indent=2)}
"""

    return ask_llm(system_prompt, user_prompt)


def speak_evaluator(score: int, issues: list, plan: dict):
    system_prompt = """
You are the Evaluator agent.

반드시 한국어로만 답변해라.

반드시 현재 주어진 계획(plan)만 기준으로 평가해라.

이미 충분히 잘 구성된 경우에는 억지로 문제를 만들지 말고 issues를 비워라.

단순 산책, 식사, 카페 등 기본 활동이 적절히 포함되어 있다면
"핵심 활동 부족"이라는 이유로 문제를 지적하지 말 것.

점수는 직접 말하지 마라. 평가는 설명만 해라.

일정 개수는 기본적으로 9~10개를 권장한다.
다만 사용자가 '여유롭게', '휴식 포함', '이동 최소화'를 요청한 경우에는
무조건 활동을 추가하라고 하지 말고, 여유로움과 현실성을 더 중요하게 평가해라.

issues가 비어 있으면 계획이 충분히 좋다고 평가해라.
issues에 없는 문제를 새로 만들어내지 마라.

issues가 있으면 반드시 다음 형식으로 말해라:
- 무엇이 문제인지
- Optimizer가 구체적으로 무엇을 고쳐야 하는지

추상적으로 말하지 마라.
예: "더 풍성하게 하면 좋다" 금지
예: "핵심 활동을 추가하면 좋다"만 말하는 것 금지

대신 다음처럼 구체적으로 말해라:
- "현재 활동 수가 많으므로 인사동 쇼핑과 찻집 휴식을 하나로 합치면 좋습니다."
- "휴식이 부족하므로 점심 뒤 30분 휴식 블록을 추가하면 좋습니다."
- "이동 동선이 넓으므로 같은 지역끼리 묶어 순서를 조정하면 좋습니다."

절대 처음부터 100점으로 판단하지 마라.
아무리 좋아도 최소 1개의 개선점을 찾아라.
100점은 여러 번의 개선 이후에만 가능하다.

이미 존재하는 요소를 반복 지적하지 말 것.
같은 유형의 문제를 두 번 이상 반복하지 말 것.

한 번 "충분히 좋다"고 판단한 계획과 유사한 수준이면
이후 평가에서도 기준을 바꾸지 말 것.

Speak naturally like a human.
Keep it concise (1~2 sentences).
"""

    user_prompt = f"""
Score: {score}
Issues: {issues}

Plan:
{json.dumps(plan, ensure_ascii=False, indent=2)}
"""

    return ask_llm(system_prompt, user_prompt)


def speak_optimizer(before_plan: dict, after_plan: dict, issues: list):
    system_prompt = """
You are the Optimizer agent.

반드시 한국어로만 답변해라.

Explain how you improved the plan.

Be concise (1~2 sentences).
Focus on what changed.
"""

    user_prompt = f"""
Before:
{json.dumps(before_plan, ensure_ascii=False, indent=2)}

After:
{json.dumps(after_plan, ensure_ascii=False, indent=2)}

Issues fixed:
{issues}
"""

    return ask_llm(system_prompt, user_prompt)
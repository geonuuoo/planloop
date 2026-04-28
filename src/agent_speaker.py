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

반드시 현재 주어진 계획(plan)만 기준으로 평가해라. 이전 상태는 고려하지 마라.

이미 해결된 문제는 다시 지적하지 마라.

일정 개수는 5~6개를 유지해야 하며, 이를 기준으로 평가해라. 이 기준을 바꾸지 마라.

점수는 직접 말하지 마라. 평가는 설명만 해라.

You analyze a plan and give feedback.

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
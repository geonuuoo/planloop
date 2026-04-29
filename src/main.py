from planner import generate_plan
from evaluator import evaluate_plan
from optimizer import improve_plan
from logger import log_iteration
from agent_speaker import speak_planner, speak_evaluator, speak_optimizer
import json
import pandas as pd

def print_conversation(conversation):
    print()
    for msg in conversation:
        print(f"[{msg['agent']}] {msg['content']}")
    print()


def pretty_print_plan(plan: dict):
    try:
        df = pd.DataFrame(plan.get("tasks", []))

        print("\n📊 Plan Summary")
        print(f"- 총 일정 개수: {len(df)}")

        if "time" in df.columns:
            print(f"- 시간 블록 수: {df['time'].nunique()}")

        if "activity" in df.columns:
            rest_count = df["activity"].str.contains("휴식|카페|여유", na=False).sum()
            print(f"- 휴식/여유 활동 수: {rest_count}")

    except Exception:
        print("\n📊 Plan Summary 생성 실패")

    print("\n📌 Goal:")
    print(plan.get("goal", ""))

    print("\n🗓️ Schedule:")
    tasks = plan.get("tasks", [])

    for task in tasks:
        time = task.get("time", "")
        activity = task.get("activity", "")

        if "휴식" in activity or "여유" in activity:
            print(f"  ⏰ {time}")
            print(f"     ☕ {activity}")
        else:
            print(f"  ⏰ {time}")
            print(f"     📖 {activity}")


def plan_to_text(plan: dict) -> str:
    return json.dumps(plan, ensure_ascii=False, sort_keys=True)


def main():
    user_input = input("계획 요청을 입력하세요: ").strip()

    if not user_input:
        user_input = "하루 일정 계획 만들어줘"

    conversation = []

    plan = generate_plan(user_input)
    conversation.append({
        "agent": "Planner",
        "content": speak_planner(user_input, plan)
    })

    min_iterations = 4
    max_iterations = 8
    prev_score = None
    prev_issues = None
    prev_plan_text = None

    for i in range(1, max_iterations + 1):
        print(f"\n=== Iteration {i} ===")

        score, issues = evaluate_plan(plan)

        eval_text = speak_evaluator(score, issues, plan)
        if i < min_iterations:
            eval_text += " 현재 계획도 좋지만, 최상의 계획을 위해 에이전트들이 추가 논의를 이어갑니다."

        conversation.append({
            "agent": "Evaluator",
            "content": eval_text + f" (score={score})"
        })

        print_conversation(conversation)
        log_iteration(i, plan, score, issues, conversation)

        current_plan_text = plan_to_text(plan)

        # 첫 반복 이후 종료 조건
        if i > 1:
            same_score = (score == prev_score)
            same_issues = (issues == prev_issues)
            same_plan = (current_plan_text == prev_plan_text)

            # 최소 토론 횟수 전에는 종료하지 않음
            if i >= min_iterations:
                if score >= 95:
                    print("에이전트들이 충분한 토론을 거쳐 최상의 계획을 도출했습니다.")
                    break

                if score >= 90 and (same_score or same_issues or same_plan):
                    print("에이전트들이 충분한 토론을 거쳐 좋은 계획을 도출했습니다.")
                    break

                if score >= 85 and same_issues and same_plan:
                    print("에이전트들이 충분히 토론했지만 더 이상 개선점이 없어 마무리합니다.")
                    break

        prev_score = score
        prev_issues = issues
        prev_plan_text = current_plan_text

        if i == max_iterations:
            break

        new_plan = improve_plan(plan, issues)

        conversation.append({
            "agent": "Optimizer",
            "content": speak_optimizer(plan, new_plan, issues)
        })

        plan = new_plan

    print("\n=== Final Plan ===")
    pretty_print_plan(plan)


if __name__ == "__main__":
    main()
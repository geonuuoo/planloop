import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from planner import generate_plan
from evaluator import evaluate_plan

def test_generate_plan():
    plan = generate_plan("하루 일정 만들어줘")
    assert "tasks" in plan
    assert isinstance(plan["tasks"], list)

def test_evaluate_plan():
    sample_plan = {
        "goal": "테스트",
        "tasks": [
            {"time": "10:00", "activity": "공부"},
            {"time": "11:00", "activity": "휴식"}
        ]
    }

    score, issues = evaluate_plan(sample_plan)
    assert isinstance(score, int)
    assert isinstance(issues, list)
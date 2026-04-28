import json
import os


def log_iteration(iteration: int, plan: dict, score: int, issues: list, conversation: list):
    os.makedirs("docs", exist_ok=True)

    with open("docs/ralph-log.md", "a", encoding="utf-8") as f:
        f.write(f"\n# Iteration {iteration}\n\n")

        f.write("## Agent Conversation\n")
        for msg in conversation:
            f.write(f"- **{msg['agent']}**: {msg['content']}\n")

        f.write("\n## Evaluation Summary\n")
        f.write(f"- Score: {score}\n")

        if issues:
            f.write("- Issues:\n")
            for issue in issues:
                f.write(f"  - {issue}\n")
        else:
            f.write("- Issues: 없음\n")

        f.write("\n## Current Plan\n")
        f.write("```json\n")
        f.write(json.dumps(plan, ensure_ascii=False, indent=2))
        f.write("\n```\n")
        f.write("\n---\n")
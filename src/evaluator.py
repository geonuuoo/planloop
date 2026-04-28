def evaluate_plan(plan: dict):
    issues = []
    tasks = plan.get("tasks", [])

    if not tasks:
        return 20, ["일정이 비어 있음"]

    total_tasks = len(tasks)

    # 전체 일정 개수 기준
    if total_tasks > 30:
        issues.append("일정 개수가 과도하게 많음")
    elif total_tasks > 24:
        issues.append("일정 개수가 다소 많음")

    # 하루별 일정 개수 계산
    day_counts = {}
    for task in tasks:
        time_text = task.get("time", "").strip()
        if time_text:
            day = time_text.split()[0]
        else:
            day = "unknown"
        day_counts[day] = day_counts.get(day, 0) + 1

    # 하루 목표 개수: 5~6개
    if any(count < 5 for count in day_counts.values()):
        issues.append("일정이 너무 적음 (목표: 하루 5~6개)")

    if any(count > 6 for count in day_counts.values()):
        issues.append("일정이 너무 많음 (목표: 하루 5~6개)")

    # 휴식/여유 시간 포함 여부
    has_break = any(
        "휴식" in task.get("activity", "")
        or "break" in task.get("activity", "").lower()
        or "여유" in task.get("activity", "")
        for task in tasks
    )

    if not has_break:
        issues.append("휴식 또는 여유 시간이 없음")

    # 활동 설명이 너무 긴지
    for task in tasks:
        activity = task.get("activity", "")
        if len(activity) > 60:
            issues.append("활동 설명이 너무 김")
            break

    # 중복 시간대 체크
    seen_times = set()
    for task in tasks:
        time_slot = task.get("time", "")
        if time_slot in seen_times:
            issues.append("중복 시간대가 있음")
            break
        seen_times.add(time_slot)

    # 점수 계산
    score = 100 - len(issues) * 20
    score = max(score, 0)

    return score, issues
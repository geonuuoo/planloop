def evaluate_plan(plan: dict):
    issues = []
    tasks = plan.get("tasks", [])

    if not tasks:
        return 20, ["일정이 비어 있음"]

    total_tasks = len(tasks)

    support_keywords = [
        "휴식", "쉬는", "break", "카페", "점심", "저녁", "식사",
        "이동", "준비", "정리", "마무리", "자유 시간", "개인 시간", "취침"
    ]

    # 보조 활동 제외 핵심 활동
    core_tasks = []
    for task in tasks:
        activity = task.get("activity", "").lower()
        is_support = any(keyword.lower() in activity for keyword in support_keywords)

        if not is_support:
            core_tasks.append(task)

    core_count = len(core_tasks)

    # 🔥 전체 블록 수 기준 (9~10개 권장)
    if total_tasks < 8:
        issues.append("전체 일정 블록이 너무 적음")
    elif total_tasks > 11:
        issues.append("전체 일정 블록이 너무 많음")
    elif total_tasks == 8:
        issues.append("전체 일정 블록이 다소 적음")
    elif total_tasks == 11:
        issues.append("전체 일정 블록이 다소 많음")

    # 🔥 핵심 활동 수 기준
    if core_count < 5:
        issues.append("핵심 활동이 너무 적음")
    elif core_count > 8:
        issues.append("핵심 활동이 너무 많음")

    # 휴식 포함 여부
    has_break = any(
        any(keyword.lower() in task.get("activity", "").lower()
            for keyword in ["휴식", "쉬는", "break", "여유", "카페", "식사"])
        for task in tasks
    )

    if not has_break:
        issues.append("휴식 또는 여유 시간이 없음")

    # 활동 설명 길이
    for task in tasks:
        activity = task.get("activity", "")
        if len(activity) > 60:
            issues.append("활동 설명이 너무 김")
            break

    # 중복 시간
    seen_times = set()
    for task in tasks:
        time_slot = task.get("time", "")
        if time_slot in seen_times:
            issues.append("중복 시간대가 있음")
            break
        seen_times.add(time_slot)

    # 🔥 점수 계산
    score = 100

    for issue in issues:
        if "일정이 비어 있음" in issue:
            score -= 80
        elif "전체 일정 블록이 너무 적음" in issue:
            score -= 20
        elif "전체 일정 블록이 너무 많음" in issue:
            score -= 20
        elif "전체 일정 블록이 다소 적음" in issue:
            score -= 10
        elif "전체 일정 블록이 다소 많음" in issue:
            score -= 10
        elif "핵심 활동이 너무 적음" in issue:
            score -= 15
        elif "핵심 활동이 너무 많음" in issue:
            score -= 15
        elif "휴식 또는 여유 시간이 없음" in issue:
            score -= 15
        elif "활동 설명이 너무 김" in issue:
            score -= 5
        elif "중복 시간대가 있음" in issue:
            score -= 25

    score = max(score, 0)
    if not issues and score == 100:
        score = 95
    if issues and score > 90:
        score = 90
        
    return score, issues
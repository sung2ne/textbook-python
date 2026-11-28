# 새 파일: task_assign.py
def assign_tasks(members: list, tasks: list) -> dict:
    """팀원에게 작업을 순서대로 배분합니다."""
    assignment = {member: [] for member in members}
    for i, task in enumerate(tasks):
        member = members[i % len(members)]
        assignment[member].append(task)
    return assignment

members = ["지수", "민준", "현우"]
tasks = ["디자인 검토", "코드 리뷰", "문서 작성", "배포 테스트", "QA", "보고서 작성"]

result = assign_tasks(members, tasks)
for member, assigned in result.items():
    print(f"{member}: {', '.join(assigned)}")

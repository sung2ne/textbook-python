# 새 파일: daily_task.py
import random
from datetime import date

def pick_task(tasks: list) -> str:
    """오늘의 작업을 무작위로 하나 고릅니다."""
    today = date.today()
    # 오늘 날짜를 시드로 사용 — 같은 날은 항상 같은 결과
    random.seed(today.toordinal())
    return random.choice(tasks)

tasks = [
    "코드 리뷰 1건",
    "문서 1페이지 작성",
    "유닛 테스트 1개 추가",
    "리팩터링 함수 1개",
    "새 라이브러리 30분 탐색",
]

today = date.today()
task = pick_task(tasks)
print(f"[{today}] 오늘의 자기계발 과제: {task}")

# 수정: type_hints.py
# Python 3.10+ — | 연산자 사용 가능
def find_student(name: str, students: list[str]) -> str | None:
    if name in students:
        return name
    return None

# 예전 표기 — Python 3.9 이하에서 쓰던 방식(지금도 동작함)
from typing import Optional

def find_student_old(name: str, students: list[str]) -> Optional[str]:
    if name in students:
        return name
    return None

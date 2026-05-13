# Python 3.10+ — | 연산자 사용 가능
def find_student(name: str, students: list[str]) -> str | None:
    if name in students:
        return name
    return None

# Python 3.9 이하
from typing import Optional

def find_student_old(name: str, students: list[str]) -> Optional[str]:
    if name in students:
        return name
    return None

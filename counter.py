# 새 파일: counter.py
def make_greeting(name: str, count: int) -> str:
    return f"{name}님, 오늘 {count}번째 방문이군요!"

visit_count = 1
print(make_greeting("지수", visit_count))
visit_count += 1
print(make_greeting("지수", visit_count))

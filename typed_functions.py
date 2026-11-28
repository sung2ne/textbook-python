# 새 파일: typed_functions.py
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str, age: int) -> str:
    if age < 20:
        return f"안녕하세요, {name}님!"
    return f"반갑습니다, {name}님."

def top_n(scores: list[tuple[str, int]], n: int = 3) -> list[tuple[str, int]]:
    return sorted(scores, key=lambda x: x[1], reverse=True)[:n]

def word_count(text: str) -> dict[str, int]:
    result: dict[str, int] = {}
    for word in text.split():
        result[word] = result.get(word, 0) + 1
    return result

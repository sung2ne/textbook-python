# 새 파일: typed_utils.py
from datetime import date

def days_until(target: date) -> int:
    """오늘부터 목표 날짜까지 남은 일 수를 반환합니다."""
    return (target - date.today()).days

def clamp(value: float, min_val: float, max_val: float) -> float:
    """값을 min_val과 max_val 사이로 제한합니다."""
    return max(min_val, min(value, max_val))

def truncate(text: str, max_len: int, suffix: str = "...") -> str:
    """문자열이 max_len을 넘으면 suffix를 붙여 자릅니다."""
    if len(text) <= max_len:
        return text
    return text[:max_len - len(suffix)] + suffix

if __name__ == "__main__":
    print(clamp(150, 0, 100))          # 100
    print(clamp(-5, 0, 100))           # 0
    print(truncate("안녕하세요 반갑습니다", 7))  # 안녕하세...

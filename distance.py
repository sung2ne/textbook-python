# 새 파일: distance.py
import math

def distance(p1: tuple, p2: tuple) -> float:
    """두 점 사이의 거리를 계산합니다."""
    x1, y1 = p1
    x2, y2 = p2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def midpoint(p1: tuple, p2: tuple) -> tuple:
    """두 점의 중간 좌표를 반환합니다."""
    x1, y1 = p1
    x2, y2 = p2
    return (x1 + x2) / 2, (y1 + y2) / 2

a = (0, 0)
b = (3, 4)

print(f"거리: {distance(a, b):.2f}")
mid = midpoint(a, b)
print(f"중간점: {mid}")

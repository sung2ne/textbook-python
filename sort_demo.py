# 수정: sort_demo.py
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sorted() — 새 리스트를 반환, 원본 보존
result = sorted(numbers)
print(numbers)   # [3, 1, 4, 1, 5, 9, 2, 6]  — 원본 그대로
print(result)    # [1, 1, 2, 3, 4, 5, 6, 9]   — 새 리스트

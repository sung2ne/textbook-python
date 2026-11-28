# 수정: comprehension.py
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 짝수만 골라 제곱
even_squares = [n ** 2 for n in numbers if n % 2 == 0]
print(even_squares)   # [4, 16, 36, 64, 100]

# 80점 이상 점수만
scores = [92, 85, 78, 95, 88, 61, 73]
passed = [s for s in scores if s >= 80]
print(passed)   # [92, 85, 95, 88]

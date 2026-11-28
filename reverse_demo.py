# 새 파일: reverse_demo.py
numbers = [1, 2, 3, 4, 5]

# .reverse() — 원본 수정, 반환값은 None
numbers.reverse()
print(numbers)   # [5, 4, 3, 2, 1]

# reversed() — 이터레이터 반환, 원본 보존
numbers2 = [1, 2, 3, 4, 5]
rev = list(reversed(numbers2))
print(numbers2)   # [1, 2, 3, 4, 5]  — 원본 그대로
print(rev)        # [5, 4, 3, 2, 1]

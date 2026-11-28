# 수정: identity.py
a = [1, 2, 3]
b = a
c = [1, 2, 3]  # 새로 만든 리스트

print(a == b)   # True  — 값이 같음
print(a is b)  # True  — 같은 객체

print(a == c)  # True  — 값이 같음
print(a is c)  # False — 다른 객체

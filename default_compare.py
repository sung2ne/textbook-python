# 새 파일: default_compare.py
# int는 불변 — 문제 없음
def add(x, n=0):
    n = n + x
    return n

print(add(1))   # 1
print(add(2))   # 2 (이전 호출 영향 없음)
print(add(3))   # 3

# list는 가변 — 함정!
def append_item(x, lst=[]):
    lst.append(x)
    return lst

print(append_item(1))   # [1]
print(append_item(2))   # [1, 2]  ← 이전 호출의 결과가 남아 있음
print(append_item(3))   # [1, 2, 3]

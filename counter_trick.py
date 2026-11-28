# 새 파일: counter_trick.py
def count_calls(_cache={"n": 0}):
    _cache["n"] += 1
    return _cache["n"]

print(count_calls())   # 1
print(count_calls())   # 2
print(count_calls())   # 3

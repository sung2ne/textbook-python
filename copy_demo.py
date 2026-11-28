# 수정: copy_demo.py
import copy

nested = [[1, 2], [3, 4]]
deep = copy.deepcopy(nested)

deep[0].append(99)
print(nested)   # [[1, 2], [3, 4]] — 원본 안전
print(deep)     # [[1, 2, 99], [3, 4]]

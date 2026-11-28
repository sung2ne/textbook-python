# 새 파일: func_immutable.py
def change(x):
    x = x + 1

n = 10
change(n)
print(n)   # 10 — 바뀌지 않음

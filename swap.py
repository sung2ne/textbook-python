# 새 파일: swap.py
x = 10
y = 20

x, y = y, x   # 오른쪽이 먼저 튜플 (20, 10)이 되고, 왼쪽에 언패킹됩니다

print(x)   # 20
print(y)   # 10

# 새 파일: even_sum.py
total = 0

for i in range(1, 11):
    if i % 2 != 0:   # 홀수이면 건너뜀
        continue
    total += i
    print(f"{i} 더함")

print(f"짝수 합: {total}")

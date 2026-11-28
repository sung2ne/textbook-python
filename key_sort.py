# 수정: key_sort.py
scores = [
    ("김민준", 85),
    ("이지수", 92),
    ("박현우", 78),
    ("최유나", 95),
    ("정태양", 88),
]

# 점수(인덱스 1) 기준 내림차순 정렬
sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)
for name, score in sorted_scores:
    print(f"{name}: {score}")

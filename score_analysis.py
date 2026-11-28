# 새 파일: score_analysis.py
def top_n(scores: list, n: int = 3) -> list:
    """점수 튜플 리스트에서 상위 n명을 반환합니다."""
    return sorted(scores, key=lambda x: x[1], reverse=True)[:n]

scores = [
    ("김민준", 85), ("이지수", 92), ("박현우", 78),
    ("최유나", 95), ("정태양", 88), ("한소희", 91),
]

print("=== 상위 3명 ===")
for rank, (name, score) in enumerate(top_n(scores), start=1):
    print(f"{rank}위: {name} — {score}점")

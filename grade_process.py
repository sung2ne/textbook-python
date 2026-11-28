# 새 파일: grade_process.py
def process_grades(scores: dict) -> dict:
    """점수를 받아 등급을 계산합니다."""
    def to_grade(score: int) -> str:
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        return "F"

    return {name: (score, to_grade(score)) for name, score in scores.items()}

scores = {"지수": 92, "민준": 85, "현우": 78, "유나": 55, "태양": 88}
result = process_grades(scores)

for name, (score, grade) in result.items():
    print(f"{name}: {score}점 → {grade}")

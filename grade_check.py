# 새 파일: grade_check.py
scores = [88, 72, 95, 54, 83, 67, 49, 91]

total = 0
fail_count = 0

for score in scores:
    total += score
    if score < 60:
        print(f"낙제 점수 발견: {score}점")
        fail_count += 1

average = total / len(scores)
print(f"\n전체 평균: {average:.1f}점")
print(f"낙제 인원: {fail_count}명")

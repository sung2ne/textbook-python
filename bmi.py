# 새 파일: bmi.py
# BMI 계산기 — PART 02 미니 프로젝트

# 상수: BMI 분류 기준 (WHO 기준)
BMI_UNDERWEIGHT = 18.5
BMI_OVERWEIGHT = 25.0
BMI_OBESE = 30.0

# 입력
weight = float(input("체중(kg): "))
height = float(input("키(cm): "))

# 계산
height_m = height / 100
bmi = round(weight / (height_m ** 2), 2)

# 등급 판단
if bmi < BMI_UNDERWEIGHT:
    grade = "저체중"
elif bmi < BMI_OVERWEIGHT:
    grade = "정상"
elif bmi < BMI_OBESE:
    grade = "과체중"
else:
    grade = "비만"

# 출력
print()
print("========== BMI 결과 ==========")
print(f"  체중: {weight} kg")
print(f"  키:   {height} cm")
print(f"  BMI:  {bmi}")
print(f"  등급: {grade}")
print("================================")

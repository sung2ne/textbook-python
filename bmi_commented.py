# 상수: 세계보건기구(WHO) BMI 분류 기준
BMI_UNDERWEIGHT = 18.5
BMI_NORMAL = 25.0
BMI_OVERWEIGHT = 30.0

# 입력: cm 단위로 받아 m로 변환
weight = float(input("체중(kg): "))
height_cm = float(input("키(cm): "))
height_m = height_cm / 100

# BMI 계산 (체중을 키의 제곱으로 나눔)
bmi = round(weight / (height_m ** 2), 2)

print(f"BMI: {bmi}")

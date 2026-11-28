# 수정: bmi.py
# BMI 계산기 — 반복 기능 추가

BMI_UNDERWEIGHT = 18.5
BMI_OVERWEIGHT = 25.0
BMI_OBESE = 30.0

print("BMI 계산기입니다. 종료하려면 체중에 0을 입력하세요.")
print()

while True:
    weight = float(input("체중(kg, 0 입력 시 종료): "))

    if weight == 0:
        print("프로그램을 종료합니다.")
        break

    height = float(input("키(cm): "))
    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)

    if bmi < BMI_UNDERWEIGHT:
        grade = "저체중"
    elif bmi < BMI_OVERWEIGHT:
        grade = "정상"
    elif bmi < BMI_OBESE:
        grade = "과체중"
    else:
        grade = "비만"

    print()
    print("========== BMI 결과 ==========")
    print(f"  체중: {weight} kg")
    print(f"  키:   {height} cm")
    print(f"  BMI:  {bmi}")
    print(f"  등급: {grade}")
    print("================================")
    print()

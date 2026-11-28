# 새 파일: ticket.py
age = int(input("나이를 입력하세요: "))

if age < 8:
    price = 0
    label = "무료(미취학)"
elif age < 13:
    price = 2000
    label = "어린이"
elif age < 19:
    price = 3000
    label = "청소년"
elif age < 65:
    price = 5000
    label = "일반"
else:
    price = 3000
    label = "경로"

print(f"{label} 요금: {price:,}원")

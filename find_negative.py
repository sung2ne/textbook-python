# 새 파일: find_negative.py
sales = [120, 350, 80, -45, 200, 130]

for sale in sales:
    if sale < 0:
        print(f"이상 거래 발견: {sale}")
        break
    print(f"정상 처리: {sale}")

print("검사 완료")

# 새 파일: currency.py
rate = 1380.5   # 환율 (달러당 원화)

won = float(input("원화 금액을 입력하세요: "))
dollar = won / rate

print(f"{won:,.0f}원 = ${dollar:.2f}")

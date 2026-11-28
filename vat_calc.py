# 새 파일: vat_calc.py
price = 50000
vat_rate = 0.1

vat = price * vat_rate
total = price + vat

print(f"공급가: {price}원")
print(f"부가세: {int(vat)}원")
print(f"합계:   {int(total)}원")

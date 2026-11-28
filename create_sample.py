# 새 파일: create_sample.py
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "1월"

ws["A1"] = "월"
ws["B1"] = "지역"
ws["C1"] = "매출"

ws["A2"] = "1월"
ws["B2"] = "서울"
ws["C2"] = 1500000

ws["A3"] = "1월"
ws["B3"] = "부산"
ws["C3"] = 870000

ws["A4"] = "1월"
ws["B4"] = "대구"
ws["C4"] = 0

wb.save("data/2024-01.xlsx")
print("샘플 파일 생성 완료: data/2024-01.xlsx")

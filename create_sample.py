# 수정: create_sample.py
from openpyxl import Workbook

wb = Workbook()

ws1 = wb.active
ws1.title = "서울"
ws1["A1"] = "월"
ws1["B1"] = "매출"
ws1["A2"] = "1월"
ws1["B2"] = 1500000

ws2 = wb.create_sheet("부산")
ws2["A1"] = "월"
ws2["B1"] = "매출"
ws2["A2"] = "1월"
ws2["B2"] = 870000

ws3 = wb.create_sheet("대구")
ws3["A1"] = "월"
ws3["B1"] = "매출"
ws3["A2"] = "1월"
ws3["B2"] = 430000

wb.save("data/2024-01.xlsx")
print("멀티 시트 파일 생성 완료")

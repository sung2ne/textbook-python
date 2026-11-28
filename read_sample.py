# 새 파일: read_sample.py
from openpyxl import load_workbook

wb = load_workbook("data/2024-01.xlsx")
ws = wb.active

print("시트 이름:", ws.title)
print("A1 값:", ws["A1"].value)
print("B1 값:", ws["B1"].value)
print("C1 값:", ws["C1"].value)
print()
print("A2 값:", ws["A2"].value)
print("B2 값:", ws["B2"].value)
print("C2 값:", ws["C2"].value)

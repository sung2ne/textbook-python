# 새 파일: sheet_demo.py
from openpyxl import load_workbook

wb = load_workbook("data/2024-01.xlsx")

# 1. 현재 활성 시트 (기본값, 보통 첫 번째 시트)
ws = wb.active
print("활성 시트:", ws.title)

# 2. 이름으로 접근
ws = wb["1월"]
print("이름으로 접근:", ws.title)

# 3. 시트 이름 목록 확인
print("전체 시트 목록:", wb.sheetnames)

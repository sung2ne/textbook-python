# 수정: create_sample.py
from openpyxl import Workbook


def create_month_file(month, data):
    wb = Workbook()
    ws = wb.active
    ws.title = "서울"
    ws["A1"] = "월"
    ws["B1"] = "매출"
    for i, (m, sales) in enumerate(data, start=2):
        ws.cell(row=i, column=1, value=m)
        ws.cell(row=i, column=2, value=sales)

    ws2 = wb.create_sheet("부산")
    ws2["A1"] = "월"
    ws2["B1"] = "매출"

    filename = f"data/2024-{month:02d}.xlsx"
    wb.save(filename)
    print(f"생성 완료: {filename}")


create_month_file(1, [("1월", 1500000), ("1월", 870000)])
create_month_file(2, [("2월", 1620000), ("2월", 940000)])
create_month_file(3, [("3월", 1780000), ("3월", 1020000)])

# 수정: clean.py
from openpyxl import load_workbook


def get_header(ws):
    for row in ws.iter_rows(max_row=1, values_only=True):
        return row
    return None


def filter_rows(ws, col_index, min_value):
    result = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        value = row[col_index]
        if value is not None and value > min_value:
            result.append(row)
    return result


if __name__ == "__main__":
    wb = load_workbook("data/2024-01.xlsx")
    ws = wb["서울"]

    header = get_header(ws)
    rows = filter_rows(ws, col_index=1, min_value=0)

    print("헤더:", header)
    for row in rows:
        print(row)

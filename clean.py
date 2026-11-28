# 수정: clean.py
from pathlib import Path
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


def merge_sheets(wb):
    all_rows = []
    header = None

    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i == 0:
                if header is None:
                    header = row
            else:
                if any(cell is not None for cell in row):
                    all_rows.append(row)

    return header, all_rows


def merge_files(file_paths):
    all_rows = []
    header = None

    for file_path in file_paths:
        wb = load_workbook(file_path)
        file_header, rows = merge_sheets(wb)

        if header is None:
            header = file_header

        all_rows.extend(rows)
        print(f"  처리 완료: {file_path} ({len(rows)}행)")

    return header, all_rows


if __name__ == "__main__":
    file_paths = sorted(Path("data").glob("*.xlsx"))
    header, all_rows = merge_files(file_paths)
    print(f"\n헤더: {header}")
    print(f"총 {len(all_rows)}행")

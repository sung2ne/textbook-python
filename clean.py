# 수정: clean.py
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment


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
    total = len(file_paths)

    for i, file_path in enumerate(file_paths, start=1):
        print(f"[{i}/{total}] 처리 중: {Path(file_path).name}", end=" ")
        try:
            wb = load_workbook(file_path)
            file_header, rows = merge_sheets(wb)

            if header is None:
                header = file_header

            all_rows.extend(rows)
            print(f"-> {len(rows)}행")
        except Exception as e:
            print(f"-> 건너뜀 ({e})")

    return header, all_rows


def save_to_excel(header, rows, output_path):
    wb = Workbook()
    ws = wb.active
    ws.title = "전체 현황"

    ws.append(header)

    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(
        start_color="4472C4",
        end_color="4472C4",
        fill_type="solid"
    )
    header_align = Alignment(horizontal="center", vertical="center")

    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_align

    for row in rows:
        ws.append(row)

    for col_idx, col_header in enumerate(header, start=1):
        col_letter = ws.cell(row=1, column=col_idx).column_letter
        ws.column_dimensions[col_letter].width = max(len(str(col_header)) + 4, 12)

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output)
    print(f"저장 완료: {output} (헤더 {len(header)}열, 데이터 {len(rows)}행)")


if __name__ == "__main__":
    src = Path("data")
    out = Path("output/result.xlsx")

    file_paths = sorted(src.glob("*.xlsx"))
    if not file_paths:
        print(f"처리할 파일이 없습니다: {src}")
    else:
        header, all_rows = merge_files(file_paths)
        if header and all_rows:
            save_to_excel(header, all_rows, out)

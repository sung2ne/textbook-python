# 수정: save_demo.py
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


def save_to_excel(header, rows, output_path):
    wb = Workbook()
    ws = wb.active
    ws.title = "전체 현황"

    # 헤더 쓰기
    ws.append(header)

    # 헤더 서식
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

    # 데이터 쓰기
    for row in rows:
        ws.append(row)

    # 열 너비 자동 조절 (헤더 길이 기준)
    for col_idx, col_header in enumerate(header, start=1):
        col_letter = ws.cell(row=1, column=col_idx).column_letter
        ws.column_dimensions[col_letter].width = max(len(str(col_header)) + 4, 12)

    wb.save(output_path)
    print(f"저장 완료: {output_path} (헤더 {len(header)}열, 데이터 {len(rows)}행)")


if __name__ == "__main__":
    header = ("월", "지역", "매출")
    rows = [
        ("1월", "서울", 1500000),
        ("1월", "부산", 870000),
        ("2월", "서울", 1620000),
    ]
    save_to_excel(header, rows, "output/result.xlsx")

# 수정: merge_demo.py
from pathlib import Path
from openpyxl import load_workbook

def merge_sheets(wb):
    """
    Workbook 안의 모든 시트 데이터를 합칩니다.
    반환값: (header, all_rows)
    """
    all_rows = []
    header = None

    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]

        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i == 0:
                # 헤더 행: 첫 시트에서만 저장
                if header is None:
                    header = row
            else:
                # 데이터 행: 빈 행 건너뛰기
                if any(cell is not None for cell in row):
                    all_rows.append(row)

    return header, all_rows


def merge_files(file_paths):
    """
    여러 파일을 받아 모든 시트 데이터를 합칩니다.
    file_paths: Path 객체나 문자열 경로의 리스트
    반환값: (header, all_rows)
    """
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
    print(f"파일 {len(file_paths)}개 발견")

    header, all_rows = merge_files(file_paths)

    print(f"\n헤더: {header}")
    print(f"총 {len(all_rows)}행")
    for row in all_rows:
        print(row)

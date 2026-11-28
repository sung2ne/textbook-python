# 새 파일: batch_demo.py
from pathlib import Path
from openpyxl import load_workbook


def process_files(src_dir):
    src = Path(src_dir)

    if not src.exists():
        print(f"폴더가 없습니다: {src}")
        return

    files = sorted(src.glob("*.xlsx"))
    print(f"{len(files)}개 파일 발견")

    for file in files:
        print(f"처리 중: {file.name}", end=" ")
        try:
            wb = load_workbook(file)
            total_rows = 0
            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                total_rows += ws.max_row - 1  # 헤더 제외
            print(f"-> {len(wb.sheetnames)}개 시트, {total_rows}행")
        except Exception as e:
            print(f"-> 오류: {e}")


if __name__ == "__main__":
    process_files("data")

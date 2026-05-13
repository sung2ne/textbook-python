from pathlib import Path
from openpyxl import load_workbook

# ... (위 함수들 포함)

if __name__ == "__main__":
    file_paths = sorted(Path("data").glob("*.xlsx"))
    print(f"파일 {len(list(file_paths))}개 발견")

    file_paths = sorted(Path("data").glob("*.xlsx"))
    header, all_rows = merge_files(file_paths)

    print(f"\n헤더: {header}")
    print(f"총 {len(all_rows)}행")
    for row in all_rows:
        print(row)

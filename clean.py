import argparse
import logging
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def get_header(ws):
    for row in ws.iter_rows(max_row=1, values_only=True):
        return row
    return None


def filter_rows(ws, col_index=1, min_value=0):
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


def merge_files(file_paths, min_value=0):
    all_rows = []
    header = None
    total = len(file_paths)
    skipped = []

    for i, file_path in enumerate(file_paths, start=1):
        logging.info("[%d/%d] 처리 중: %s", i, total, Path(file_path).name)
        try:
            wb = load_workbook(file_path)
            file_header, rows = merge_sheets(wb)

            if header is None:
                header = file_header

            all_rows.extend(rows)
            logging.info("  -> %d행 추가", len(rows))
        except Exception as e:
            logging.warning("  -> 건너뜀: %s", e)
            skipped.append(str(file_path))

    if skipped:
        logging.warning("건너뜀 파일 %d개: %s", len(skipped), ", ".join(skipped))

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
        fill_type="solid",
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
    logging.info("저장 완료: %s (헤더 %d열, 데이터 %d행)", output, len(header), len(rows))


def main():
    parser = argparse.ArgumentParser(description="엑셀 파일 일괄 정리 스크립트")
    parser.add_argument("--src", required=True, help="입력 폴더 경로 (xlsx 파일이 있는 폴더)")
    parser.add_argument(
        "--out",
        default="output/result.xlsx",
        help="출력 파일 경로 (기본값: output/result.xlsx)",
    )
    parser.add_argument(
        "--min",
        type=int,
        default=0,
        help="매출 최솟값 필터 (이 값 이하인 행 제외, 기본값: 0)",
    )
    args = parser.parse_args()

    src = Path(args.src)
    if not src.exists():
        logging.error("폴더가 없습니다: %s", src)
        raise SystemExit(1)

    file_paths = sorted(src.glob("*.xlsx"))
    if not file_paths:
        logging.warning("처리할 .xlsx 파일이 없습니다: %s", src)
        raise SystemExit(0)

    logging.info("파일 %d개 발견: %s", len(file_paths), src)

    header, all_rows = merge_files(file_paths, min_value=args.min)

    if not header or not all_rows:
        logging.warning("저장할 데이터가 없습니다.")
        raise SystemExit(0)

    save_to_excel(header, all_rows, args.out)
    logging.info("완료!")


if __name__ == "__main__":
    main()

# 새 파일: cli_demo.py
import argparse

parser = argparse.ArgumentParser(description="엑셀 정리 스크립트")
parser.add_argument("--src", required=True, help="입력 폴더 경로")
parser.add_argument("--out", default="output/result.xlsx", help="출력 파일 경로")
args = parser.parse_args()

print(args.src)
print(args.out)

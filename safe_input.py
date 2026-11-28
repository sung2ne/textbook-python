# 새 파일: safe_input.py
def get_number(prompt: str) -> float:
    """유효한 숫자를 입력받을 때까지 반복합니다."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("숫자를 입력해주세요.")

n = get_number("숫자를 입력하세요: ")
print(f"입력한 숫자: {n}")

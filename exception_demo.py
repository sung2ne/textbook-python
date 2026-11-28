# 수정: exception_demo.py
try:
    n = int(input("숫자를 입력하세요: "))
    result = 100 / n
    print(f"100 / {n} = {result}")
except ValueError as e:
    print(f"값 오류: {e}")
except ZeroDivisionError as e:
    print(f"나누기 오류: {e}")

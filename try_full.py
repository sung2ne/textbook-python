# 새 파일: try_full.py
try:
    n = int(input("숫자: "))
    result = 100 / n
except ValueError:
    print("숫자가 아닙니다.")
except ZeroDivisionError:
    print("0은 안 됩니다.")
else:
    # 예외가 발생하지 않았을 때만 실행
    print(f"결과: {result}")
finally:
    # 예외 발생 여부와 관계없이 항상 실행
    print("계산 완료")

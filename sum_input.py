# 새 파일: sum_input.py
total = 0
count = 0

print("숫자를 입력하세요. Enter만 누르면 합계를 보여줍니다.")

while True:
    text = input("숫자: ")

    if text == "":
        break

    total += float(text)
    count += 1

if count > 0:
    print(f"\n입력한 숫자: {count}개")
    print(f"합계: {total}")
    print(f"평균: {total / count:.2f}")
else:
    print("입력한 숫자가 없습니다.")

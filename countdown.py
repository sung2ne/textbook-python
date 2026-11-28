# 수정: countdown.py
while True:
    text = input("입력 (quit 입력 시 종료): ")

    if text == "quit":
        print("종료합니다.")
        break

    print(f"입력한 내용: {text}")

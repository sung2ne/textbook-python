# 새 파일: direction.py
command = input("명령을 입력하세요 (up/down/left/right): ").strip().lower()

match command:
    case "up":
        print("위로 이동")
    case "down":
        print("아래로 이동")
    case "left":
        print("왼쪽으로 이동")
    case "right":
        print("오른쪽으로 이동")
    case _:
        print(f"알 수 없는 명령: {command}")

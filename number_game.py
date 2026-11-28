# 수정: number_game.py
import random

while True:
    secret = random.randint(1, 100)
    attempts = 0

    print("\n1에서 100 사이의 숫자를 맞혀보세요.")

    while True:
        guess = int(input("숫자 입력: "))
        attempts += 1

        if guess < secret:
            print("너무 작습니다.")
        elif guess > secret:
            print("너무 큽니다.")
        else:
            print(f"정답! {attempts}번 만에 맞혔습니다.")

            if attempts <= 3:
                rating = "천재!"
            elif attempts <= 7:
                rating = "훌륭해요!"
            elif attempts <= 10:
                rating = "잘했어요!"
            else:
                rating = "다음엔 더 잘할 수 있어요!"

            print(f"평가: {rating}")
            break

    again = input("\n다시 할까요? (y/n): ").strip().lower()
    if again != "y":
        print("게임을 종료합니다. 수고했어요!")
        break

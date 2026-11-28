# 새 파일: gugudan_select.py
dan = int(input("몇 단을 출력할까요? (2~9): "))

if 2 <= dan <= 9:
    print(f"\n{dan}단")
    print("-" * 12)
    for j in range(1, 10):
        print(f"  {dan} x {j:2d} = {dan * j:3d}")
else:
    print("2단부터 9단 사이의 숫자를 입력해주세요.")

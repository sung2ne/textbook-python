# 새 파일: greet_cli.py
def greet(name: str) -> str:
    return f"안녕하세요, {name}님! 오늘도 좋은 하루 되세요."

name = input("이름을 입력하세요: ")
print(greet(name))

# 수정: args_demo.py
def introduce(name, age):
    print(f"이름: {name}, 나이: {age}")

introduce("지수", 23)
introduce(age=23, name="지수")

def greet_with_title(name, title="님"):
    print(f"안녕하세요, {name}{title}!")

greet_with_title("지수")          # 기본값 사용
greet_with_title("지수", " 선배")  # 기본값 덮어씀

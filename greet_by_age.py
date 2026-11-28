# 새 파일: greet_by_age.py
def greet(name, age):
    if age < 10:
        return f"안녕, {name}아!"
    elif age < 20:
        return f"안녕하세요, {name}님!"
    else:
        return f"반갑습니다, {name}님."

print(greet("민준", 8))
print(greet("지수", 17))
print(greet("현우 선배", 30))

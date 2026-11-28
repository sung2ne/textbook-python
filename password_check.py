# 새 파일: password_check.py
password = input("비밀번호를 입력하세요: ")

is_long = len(password) >= 8
has_digit = any(c.isdigit() for c in password)
has_upper = any(c.isupper() for c in password)

if is_long and has_digit and has_upper:
    print("사용 가능한 비밀번호입니다.")
elif not is_long:
    print("비밀번호가 너무 짧습니다. 8자 이상 입력하세요.")
elif not has_digit:
    print("숫자를 한 개 이상 포함해야 합니다.")
else:
    print("대문자를 한 개 이상 포함해야 합니다.")

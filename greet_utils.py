# 수정: greet_utils.py
def greet(name: str) -> str:
    return f"안녕하세요, {name}님!"

def farewell(name: str) -> str:
    return f"안녕히 계세요, {name}님!"

PI = 3.14159

if __name__ == "__main__":
    # 이 파일을 직접 실행할 때만 아래 코드가 동작합니다
    # import greet_utils 할 때는 실행되지 않습니다
    print(greet("테스트"))

# 새 파일: scope_demo.py
x = 10          # 전역 변수

def show():
    y = 20      # 지역 변수
    print(x)    # 전역 변수는 함수 안에서도 읽을 수 있습니다
    print(y)

show()
print(x)        # OK
# print(y)      # 에러! y는 함수 안에서만 삽니다

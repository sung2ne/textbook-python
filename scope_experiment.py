# 수정: scope_experiment.py
x = "전역"

def test():
    print(x)    # 전역 변수를 읽는 것은 OK

def test2():
    x = "지역"   # 지역 변수 x를 새로 만든 것
    print(x)

test()
test2()
print(x)       # 전역 x는 변하지 않았습니다

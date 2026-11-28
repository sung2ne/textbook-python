# 새 파일: nonlocal_demo.py
def outer():
    x = 10

    def inner():
        nonlocal x
        x = x + 1

    inner()
    print(x)

outer()

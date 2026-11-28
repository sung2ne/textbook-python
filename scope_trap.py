# 수정: scope_trap.py
count = 0

def increment():
    global count
    count = count + 1

increment()
increment()
print(count)

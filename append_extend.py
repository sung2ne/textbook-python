# 수정: append_extend.py
a = [1, 2, 3]
a.append(4)
b = [1, 2, 3]
b.append([4, 5])

# .extend() — 다른 이터러블의 원소들을 펼쳐서 추가
c = [1, 2, 3]
c.extend([4, 5])
print(c)   # [1, 2, 3, 4, 5]

# += 도 extend와 같이 동작합니다
d = [1, 2, 3]
d += [4, 5]
print(d)   # [1, 2, 3, 4, 5]

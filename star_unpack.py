# 새 파일: star_unpack.py
numbers = [1, 2, 3, 4, 5]

first, *rest = numbers
print(first)   # 1
print(rest)    # [2, 3, 4, 5]

*head, last = numbers
print(head)    # [1, 2, 3, 4]
print(last)    # 5

first, *middle, last = numbers
print(first)   # 1
print(middle)  # [2, 3, 4]
print(last)    # 5

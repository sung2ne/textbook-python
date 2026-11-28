# 수정: strings.py
raw = "   정지수   "

print(raw.strip())            # "정지수" (앞뒤 공백 제거)
print("python".upper())        # PYTHON
print("PYTHON".lower())        # python
print("hello world".replace("world", "python"))  # hello python
print("a,b,c".split(","))      # ['a', 'b', 'c']
print("-".join(["a", "b", "c"]))   # a-b-c
print(len("안녕하세요"))        # 5

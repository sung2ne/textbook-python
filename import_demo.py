# 새 파일: import_demo.py
# 방식 1: 모듈 전체 import
import math
print(math.pi)
print(math.sqrt(16))

# 방식 2: 특정 이름만 import
from math import pi, sqrt
print(pi)
print(sqrt(16))

# 방식 3: 별칭(alias) 지정
import math as m
print(m.floor(3.7))

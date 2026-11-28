# 수정: set_demo.py
a_class = {"지수", "민준", "현우", "유나"}
b_class = {"유나", "태양", "소희", "민준"}

# 합집합 — 두 반 전체 학생
print(a_class | b_class)

# 교집합 — 두 반 모두 수강하는 학생
print(a_class & b_class)

# 차집합 — A반만 수강하는 학생
print(a_class - b_class)

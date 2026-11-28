# 수정: dict_demo.py
student = {"name": "지수", "age": 23, "score": 92}
print(student.get("grade", "없음"))
print(list(student.keys()))
print(list(student.values()))
print(list(student.items()))

# .update() — 여러 키-값을 한번에 추가/수정
student.update({"grade": "A", "score": 95})
print(student)

# .pop(key) — 키를 삭제하고 값을 반환
age = student.pop("age")
print(age)      # 23
print(student)

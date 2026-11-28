# 수정: foods.py
foods = ["샌드위치", "비빔밥", "라면"]

foods.append("떡볶이")       # 끝에 추가
print(foods)               # ['샌드위치', '비빔밥', '라면', '떡볶이']

foods.remove("라면")        # 값으로 삭제
print(foods)               # ['샌드위치', '비빔밥', '떡볶이']

last = foods.pop()         # 마지막 항목 꺼내기
print(last)                # 떡볶이
print(foods)               # ['샌드위치', '비빔밥']

foods.sort()               # 오름차순 정렬
print(foods)               # ['비빔밥', '샌드위치']

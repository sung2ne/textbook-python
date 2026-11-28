# 새 파일: csv_parser.py
row = "홍길동,30,서울"

parts = row.split(",")
name = parts[0]
age = parts[1]
city = parts[2]

print(f"이름: {name}")
print(f"나이: {age}")
print(f"도시: {city}")

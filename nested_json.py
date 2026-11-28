# 새 파일: nested_json.py
import requests

url = "https://jsonplaceholder.typicode.com/users/1"
r = requests.get(url, timeout=5)
r.raise_for_status()

user = r.json()

# 중첩 접근
print(user["name"])
print(user["address"]["city"])           # 딕셔너리 안 딕셔너리
print(user["address"]["geo"]["lat"])     # 3단계 중첩

# 수정: api_test.py
import requests

url = "https://jsonplaceholder.typicode.com/posts/9999"

try:
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    data = r.json()
    print("제목:", data.get("title", "없음"))
except requests.exceptions.HTTPError as e:
    print("HTTP 오류:", e)
except requests.exceptions.Timeout:
    print("요청 시간 초과")
except requests.exceptions.ConnectionError:
    print("네트워크 연결 오류")

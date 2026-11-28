# 수정: json_demo.py
import json

data = {
    "version": "1.0",
    "items": [
        {"id": 1, "name": "사과", "price": 1200},
        {"id": 2, "name": "배", "price": 2500},
    ],
}

# 파일로 저장
with open("items.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("저장 완료")

# 파일에서 읽기
with open("items.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(f"항목 수: {len(loaded['items'])}")
for item in loaded["items"]:
    print(f"  {item['name']}: {item['price']:,}원")

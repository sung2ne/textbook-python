# 새 파일: search.py
names = ["김민준", "이서연", "박지호", "최수아"]
target = "박지호"

for name in names:
    if name == target:
        print(f"찾았습니다: {name}")
        break
else:
    print(f"{target}은(는) 목록에 없습니다.")

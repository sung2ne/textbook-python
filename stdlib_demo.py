# 수정: stdlib_demo.py
from datetime import datetime, date, timedelta

today = date.today()
print(today)                        # 실행한 날짜(예: 2026-05-13)

now = datetime.now()
print(now.strftime("%Y년 %m월 %d일 %H시 %M분"))

# 날짜 계산
tomorrow = today + timedelta(days=1)
print(tomorrow)

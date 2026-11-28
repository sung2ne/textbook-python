# 새 파일: log_collector.py
def log(message: str, logs: list | None = None) -> list:
    """메시지를 로그 리스트에 추가합니다. logs를 생략하면 새 리스트를 만듭니다."""
    if logs is None:
        logs = []
    logs.append(message)
    return logs

session1 = log("로그인")
session1 = log("파일 열기", session1)
session1 = log("저장", session1)

session2 = log("로그인")   # 새 세션, 독립적

print("세션1:", session1)
print("세션2:", session2)

# 새 파일: safe_process.py
def process(data: list) -> list:
    """원본을 건드리지 않고 처리 결과를 반환합니다."""
    result = data.copy()   # 먼저 복사
    result = [x * 2 for x in result]
    return result

original = [1, 2, 3, 4, 5]
doubled = process(original)

print("원본:", original)
print("처리 결과:", doubled)

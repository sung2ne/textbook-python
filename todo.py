# 새 파일: todo.py
todos = ["이메일 확인", "코드 리뷰", "문서 작성"]

print("=== 오늘의 할 일 ===")
print(f"총 {len(todos)}개")
print()

for i, todo in enumerate(todos, 1):
    print(f"{i}. {todo}")

# 새 파일: multi_return.py
def min_max(numbers: list) -> tuple:
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 4, 1, 5, 9, 2, 6])
print(f"최솟값: {low}, 최댓값: {high}")

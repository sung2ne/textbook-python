# 새 파일: set_comp.py
words = ["apple", "banana", "apple", "cherry", "banana"]

unique_lengths = {len(w) for w in words}
print(unique_lengths)   # {5, 6} — 중복 없음, 순서 없음

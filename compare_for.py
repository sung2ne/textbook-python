# 새 파일: compare_for.py
names = ["alice", "bob", "charlie"]

# for문
upper_names = []
for name in names:
    upper_names.append(name.upper())

# 컴프리헨션
upper_names_comp = [name.upper() for name in names]

print(upper_names)       # ['ALICE', 'BOB', 'CHARLIE']
print(upper_names_comp)  # ['ALICE', 'BOB', 'CHARLIE']

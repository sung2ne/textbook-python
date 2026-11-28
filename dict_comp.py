# 새 파일: dict_comp.py
names = ["지수", "민준", "현우"]
scores = [92, 85, 78]

# zip()으로 두 리스트를 묶고 딕셔너리 컴프리헨션으로
score_dict = {name: score for name, score in zip(names, scores)}
print(score_dict)   # {'지수': 92, '민준': 85, '현우': 78}

# 90점 이상만 딕셔너리로
top_students = {name: score for name, score in score_dict.items() if score >= 90}
print(top_students)   # {'지수': 92}

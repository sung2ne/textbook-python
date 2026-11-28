# 수정: tuple_uses.py
location_data = {}
location_data[(37.5, 127.0)] = "서울"
location_data[(35.1, 129.0)] = "부산"
print(location_data[(37.5, 127.0)])

# 리스트는 키로 사용 불가
# location_data[[37.5, 127.0]] = "서울"
# → TypeError: cannot use 'list' as a dict key (unhashable type: 'list')

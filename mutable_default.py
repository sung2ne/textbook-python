# 수정: mutable_default.py
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

my_basket = ["오렌지"]
result = add_item("사과", my_basket)
print(result)   # ['오렌지', '사과']

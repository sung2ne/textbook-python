import requests

url = "https://jsonplaceholder.typicode.com/posts"

r = requests.get(url, params={"userId": 1})
r.raise_for_status()

posts = r.json()
print(f"게시글 수: {len(posts)}")
for post in posts[:3]:
    print(f"  - {post['title'][:40]}")

# 새 파일: posts.py
import requests


def get_posts(user_id: int) -> list[dict]:
    url = "https://jsonplaceholder.typicode.com/posts"
    r = requests.get(url, params={"userId": user_id}, timeout=5)
    r.raise_for_status()
    return r.json()


def main():
    posts = get_posts(user_id=1)
    print(f"사용자 1의 게시글: {len(posts)}개\n")
    for post in posts:
        print(f"[{post['id']}] {post['title'][:50]}")


if __name__ == "__main__":
    main()

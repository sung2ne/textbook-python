# 새 파일: api_json.py
import json
import requests


def fetch_post(post_id: int) -> dict:
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    r = requests.get(url, timeout=5)
    r.raise_for_status()
    return r.json()


def save_post(post: dict, filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=2)


def main():
    post = fetch_post(1)

    # 특정 필드만 추출
    print(f"ID   : {post['id']}")
    print(f"제목  : {post['title']}")
    print(f"본문  : {post['body'][:50]}...")

    # 파일로 저장
    save_post(post, "post_1.json")
    print("\npost_1.json 저장 완료")


if __name__ == "__main__":
    main()

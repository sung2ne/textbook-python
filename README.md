# 소설처럼 읽는 파이썬 — 실습 코드 저장소

> 특성화고·대학 저학년을 위한 파이썬 입문 — 설치부터 엑셀 자동화 포트폴리오까지

교재 본문: https://text.ibetter.kr/books/python

---

## 브랜치 전략

각 브랜치에는 해당 챕터까지의 코드가 **누적** 적용되어 있습니다.
원하는 시점의 완성된 코드를 바로 받아 실행할 수 있습니다.

| 브랜치 | 내용 |
|--------|------|
| `main` | 최종 완성 코드 (모든 챕터 포함) |
| `part01/chapter-01` | PART 01 / 01장까지의 누적 코드 |
| `part02/chapter-03` | PART 02 / 03장까지의 누적 코드 |
| … | … |

---

## 사전 요구사항

- Python 3.13 이상
- [uv](https://docs.astral.sh/uv/) (권장 패키지 관리자)

---

## 사용 방법

### 1. 저장소 클론

```bash
git clone https://github.com/sung2ne/textbook-python.git
cd textbook-python
```

### 2. 원하는 챕터로 이동

```bash
# 예: PART 02 / 03장까지의 코드
git checkout part02/chapter-03
```

### 3. 패키지 설치 및 실행

```bash
# uv 사용 (권장)
uv sync
python main.py

# pip 사용
pip install -r requirements.txt
python main.py
```

---

## 활용 팁

교재를 따라가며 직접 코딩하는 것을 추천합니다. 이 저장소는 다음과 같은 상황에서 활용하세요.

- 코드가 정상 동작하지 않을 때 비교 대상으로 활용
- 특정 챕터부터 학습을 시작하고 싶을 때 해당 브랜치에서 출발
- 전체 프로젝트 구조를 한눈에 파악하고 싶을 때 참고

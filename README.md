# 소설처럼 읽는 파이썬 — 실습 코드 저장소

[「소설처럼 읽는 파이썬」](https://text.ibetter.kr/python)(iBetter Books)의 실습 코드 저장소입니다. 본문 코드 블록 중 첫 줄에 파일 이름(`# 새 파일:`·`# 수정:`)이 있는 블록을 그대로 모아 만들었습니다(2026-11-29 본문 기준).

파이썬을 처음 배우는 사람을 위한 책입니다. 설치부터 엑셀 자동화 포트폴리오까지, 주인공 지수와 함께 코드를 읽고 쓰며 익힙니다.

---

## 사용 방법

### 저장소 클론

```bash
git clone https://github.com/sung2ne/textbook-python.git
cd textbook-python
```

### 원하는 챕터로 이동

각 브랜치에는 해당 챕터까지의 코드가 누적 적용되어 있습니다.
브랜치를 체크아웃하면 그 시점의 완전한 프로젝트를 받을 수 있습니다.

```bash
# 예: PART 02 / 03장까지의 코드
git checkout part02/chapter-03

# 예: PART 04 / 05장까지의 코드
git checkout part04/chapter-05
```

### 패키지 설치 및 실행

저장소에는 `pyproject.toml`이나 `requirements.txt`가 없고, 장마다 만든 `.py` 파일이 한 폴더에 모여 있습니다. PART 05부터 쓰는 라이브러리는 직접 설치합니다.

```bash
# uv 사용 (권장)
uv venv
uv pip install openpyxl requests
uv run <파일명>.py

# pip 사용 (macOS 기준. 윈도우는 python -m venv .venv 와 .venv\Scripts\activate)
python3 -m venv .venv
source .venv/bin/activate
pip install openpyxl requests
python <파일명>.py
```

PART 05 01장에서 만드는 `excel-cleaner` 폴더와 `pyproject.toml`은 저장소에 없습니다. PART 05 브랜치에는 PART 05 코드가 읽고 쓰는 빈 `data/`·`output/` 폴더만 들어 있으니, PART 05 파일도 저장소 폴더에서 바로 실행합니다. 저장소는 완성된 `.py` 파일을 비교용으로 모아 둔 것입니다.

사전 요구사항: Python 3.15 (3.14에서도 동작을 확인했습니다. 판에 따라 출력이 다른 곳은 본문에 밝혀 두었습니다)

---

## 폴더와 파일 규칙

| 무엇 | 어디에 |
|------|--------|
| 본문에서 `# 새 파일: X`·`# 수정: X`로 시작하는 블록 | 저장소 루트의 `X` (하위 폴더 없음) |
| 같은 이름의 블록이 여러 번 나올 때 | 그 장까지 나온 마지막 블록 (본문 블록이 파일 전체이므로) |
| PART 05가 읽고 쓰는 `data/`·`output/` 폴더 | PART 05 브랜치부터 빈 폴더(`.gitkeep`)로 들어 있음 |

- 파일 첫 줄의 `# 새 파일: X`·`# 수정: X` 주석은 본문 블록 그대로 남겼습니다. 본문에서 바뀐 줄을 표시하는 강조 표시는 뺐습니다.
- `hello.py`·`calc.py`·`grade.py`처럼 여러 장에서 같은 이름으로 다시 만드는 파일은 브랜치마다 그 장의 내용입니다. 앞 장의 내용은 앞 장 브랜치에서 봅니다.
- PART 05 05장 「합치기 전체 흐름 테스트」의 `merge_demo.py`는 본문이 두 함수를 주석 한 줄로 줄여 적었습니다. 본문 안내대로 그 자리에 `merge_sheets`와 `merge_files` 함수를 넣어 두었습니다.
- PART 05 파일(`create_sample.py`, `read_sample.py`, `clean.py` 등)은 저장소 루트에서 실행합니다. 먼저 `create_sample.py`를 실행해 `data/`에 샘플 엑셀 파일을 만듭니다.
- 브랜치에 든 파일은 그 장까지의 마지막 판이라, 앞 장에서 쓰고 끝난 파일이 뒤 장 데이터와 맞지 않을 수 있습니다. `sheet_demo.py`(PART 05 03장)는 02장의 첫 `create_sample.py`가 만든 시트 `1월`을 읽습니다. 03장부터의 `create_sample.py`는 시트를 `서울`·`부산` 등으로 만들므로, 그 데이터로 실행하면 `KeyError: 'Worksheet 1월 does not exist.'`가 납니다. `part05/chapter-02`에서 `create_sample.py`를 실행한 뒤 원래 브랜치로 돌아와 실행합니다(`data/`의 엑셀 파일은 Git이 관리하지 않아 브랜치를 바꿔도 남습니다).
- 파일 이름이 없는 짧은 예제(대화형 셸 `>>>` 예시, 설명용 조각), 셸 명령, PART 01 03장 `uv init`이 만드는 파일(`pyproject.toml`·`.python-version` 등), PART 01 06장의 `.gitignore` 실습, PART 05 09장의 `README.md`는 들어 있지 않습니다. 저장소의 `.gitignore`는 이 저장소용입니다.

---

## 브랜치 목록

PART별 챕터 브랜치 39개와 최종 완성본 `main`이 제공됩니다.

| 브랜치 | 내용 |
|--------|------|
| `part00/chapter-04` | PART 00 / 04장. 이 책 사용 설명서 |
| `part01/chapter-02` | PART 01 / 02장. 첫 코드 출력하기 |
| `part01/chapter-05` | PART 01 / 05장. VSCode 디버거 첫 체험 |
| `part01/chapter-06` | PART 01 / 06장. Git 첫 커밋 |
| `part02/chapter-01` | PART 02 / 01장. 변수와 첫 인사 |
| `part02/chapter-02` | PART 02 / 02장. 숫자 자료형과 연산 |
| `part02/chapter-03` | PART 02 / 03장. 문자열 다루기 |
| `part02/chapter-04` | PART 02 / 04장. 사용자 입력받기 |
| `part02/chapter-05` | PART 02 / 05장. 리스트 첫 만남 |
| `part02/chapter-06` | PART 02 / 06장. 주석과 코드 정돈 |
| `part02/chapter-07` | PART 02 / 07장. 에러 메시지 읽는 법 |
| `part02/chapter-08` | PART 02 / 08장. 미니 프로젝트 — BMI 계산기 |
| `part03/chapter-01` | PART 03 / 01장. if·elif·else 분기 |
| `part03/chapter-02` | PART 03 / 02장. 비교 연산과 논리 연산 |
| `part03/chapter-03` | PART 03 / 03장. while 반복 |
| `part03/chapter-04` | PART 03 / 04장. for 반복과 range |
| `part03/chapter-05` | PART 03 / 05장. break·continue |
| `part03/chapter-06` | PART 03 / 06장. match 문 |
| `part03/chapter-07` | PART 03 / 07장. 미니 프로젝트 — 숫자 맞히기 게임 |
| `part04/chapter-01` | PART 04 / 01장. 함수 첫 만남 |
| `part04/chapter-02` | PART 04 / 02장. 스코프와 이름 공간 |
| `part04/chapter-03` | PART 04 / 03장. 변수=이름표 — 이름과 객체 |
| `part04/chapter-04` | PART 04 / 04장. 함수의 함정 — 가변 기본 인자 |
| `part04/chapter-05` | PART 04 / 05장. 리스트 깊이 다루기 |
| `part04/chapter-06` | PART 04 / 06장. 튜플과 불변성 |
| `part04/chapter-07` | PART 04 / 07장. 딕셔너리와 집합 |
| `part04/chapter-08` | PART 04 / 08장. 컴프리헨션 |
| `part04/chapter-09` | PART 04 / 09장. 모듈과 import |
| `part04/chapter-10` | PART 04 / 10장. 타입 힌트 입문 |
| `part04/chapter-11` | PART 04 / 11장. 예외처리 |
| `part05/chapter-02` | PART 05 / 02장. openpyxl 설치와 첫 엑셀 읽기 |
| `part05/chapter-03` | PART 05 / 03장. Workbook·Worksheet·Cell 다루기 |
| `part05/chapter-04` | PART 05 / 04장. 데이터 필터링 |
| `part05/chapter-05` | PART 05 / 05장. 여러 시트 합치기 |
| `part05/chapter-06` | PART 05 / 06장. 새 엑셀로 저장과 서식 입히기 |
| `part05/chapter-07` | PART 05 / 07장. 폴더 일괄 처리 |
| `part05/chapter-08` | PART 05 / 08장. CLI 스크립트로 만들기 |
| `part06/chapter-02` | PART 06 / 02장. requests로 API 호출하기 |
| `part06/chapter-03` | PART 06 / 03장. JSON 다루기 |
| `main` | 최종 완성 코드 (모든 챕터 포함) |

---

## 기술 스택

- **언어**: Python 3.15 (3.14에서도 확인)
- **패키지 관리**: uv 0.13.10
- **라이브러리**: openpyxl 3.1.5 (PART 05), requests 2.34.2 (PART 06)

---

## 활용 팁

교재를 따라가며 직접 코딩하는 것을 추천합니다. 저장소의 코드는 다음과 같은 상황에서 활용하세요.

- 코드가 정상 동작하지 않을 때 비교 대상으로 활용
- 특정 챕터부터 학습을 시작하고 싶을 때 해당 브랜치에서 출발
- 전체 프로젝트 구조를 한눈에 파악하고 싶을 때 참고

---

## 라이선스

이 저장소는 [「소설처럼 읽는 파이썬」](https://text.ibetter.kr/python) 교재의 실습 코드입니다.

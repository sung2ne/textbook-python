# 새 파일: http_checker.py
print("HTTP 상태 코드 검사기 (0 입력 시 종료)")

while True:
    text = input("\n상태 코드: ")

    if text == "0":
        print("종료합니다.")
        break

    if not text.isdigit():
        print("숫자를 입력해주세요.")
        continue

    status = int(text)

    match status:
        case 200 | 201 | 204:
            print(f"{status}: 성공 — 요청이 정상 처리되었습니다.")
        case 301 | 302 | 307 | 308:
            print(f"{status}: 리다이렉트 — 다른 주소로 이동합니다.")
        case 400:
            print(f"{status}: Bad Request — 요청 형식이 잘못되었습니다.")
        case 401:
            print(f"{status}: Unauthorized — 로그인이 필요합니다.")
        case 403:
            print(f"{status}: Forbidden — 접근 권한이 없습니다.")
        case 404:
            print(f"{status}: Not Found — 요청한 리소스가 없습니다.")
        case 500:
            print(f"{status}: Internal Server Error — 서버 오류입니다.")
        case 503:
            print(f"{status}: Service Unavailable — 서버가 일시 중단 중입니다.")
        case _:
            print(f"{status}: 알 수 없는 상태 코드입니다.")

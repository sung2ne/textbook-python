# 수정: http_status.py
status = int(input("HTTP 상태 코드를 입력하세요: "))

match status:
    case 200:
        message = "200 OK — 요청 성공"
    case 201:
        message = "201 Created — 리소스 생성됨"
    case 400:
        message = "400 Bad Request — 잘못된 요청"
    case 401:
        message = "401 Unauthorized — 인증 필요"
    case 404:
        message = "404 Not Found — 찾을 수 없음"
    case 500:
        message = "500 Internal Server Error — 서버 오류"
    case _:
        message = f"{status} — 알 수 없는 상태 코드"

print(message)

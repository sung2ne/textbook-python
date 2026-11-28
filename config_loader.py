# 새 파일: config_loader.py
import json
from pathlib import Path

def load_config(path: str) -> dict:
    """JSON 설정 파일을 읽어 딕셔너리로 반환합니다.
    파일이 없거나 오류가 있으면 빈 딕셔너리를 반환합니다."""
    try:
        content = Path(path).read_text(encoding="utf-8")
        return json.loads(content)
    except FileNotFoundError:
        print(f"설정 파일을 찾을 수 없습니다: {path}")
    except json.JSONDecodeError as e:
        print(f"설정 파일 형식 오류: {e}")
    return {}

config = load_config("settings.json")
debug_mode = config.get("debug", False)
print(f"디버그 모드: {debug_mode}")

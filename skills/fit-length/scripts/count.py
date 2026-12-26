"""공백과 줄바꿈을 포함한 글자 수를 센다.

사용법: python count.py 파일 [제한]
파일 맨 앞뒤의 공백과 빈 줄은 세지 않는다.
종료 코드: 0 통과, 1 초과 또는 부족
"""
import sys
import unicodedata
from pathlib import Path


def count_chars(text):
    # 맥에서 자모가 분리되어 저장된 한글도 한 글자로 세도록 합친다.
    return len(unicodedata.normalize("NFC", text).strip())


def judge(count, limit):
    if count > limit:
        return f"초과: {count - limit}자 더 줄여야 함"
    if count * 10 < limit * 9:
        return f"부족: 제한의 90%보다 적음, {limit - count}자 남음"
    return "통과"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows에서 한글이 깨지지 않게 한다
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    count = count_chars(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    if len(sys.argv) == 2:
        print(f"{count}자 (공백 포함)")
    else:
        limit = int(sys.argv[2])
        result = judge(count, limit)
        print(f"{count}자 / {limit}자 (공백 포함) - {result}")
        sys.exit(result != "통과")

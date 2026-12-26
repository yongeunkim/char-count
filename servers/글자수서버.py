# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp>=1.10,<2"]
# ///
"""글자 수를 세는 MCP 서버. 도구는 count_chars 하나이고, 저장하는 데이터는 없다.

점검: uv run --script 글자수서버.py --check
"""
import sys
from unicodedata import normalize

from mcp.server.fastmcp import FastMCP

INSTRUCTIONS = (
    "이 서버는 글의 글자 수를 셉니다. "
    "글자 수를 말해야 할 때는 직접 세지 말고 count_chars를 쓰세요. "
    "결과에 공백 포함과 공백 제외가 함께 나오니, 사용자가 말한 기준에 맞는 숫자를 알려 주세요."
)

mcp = FastMCP("char-count", instructions=INSTRUCTIONS)


def count(text: str) -> tuple[int, int]:
    """(공백 포함, 공백 제외) 글자 수. 한글은 완성된 글자 하나를 한 자로 세고, 줄바꿈은 한 자로 센다."""
    text = normalize("NFC", text).replace("\r\n", "\n")
    return len(text), len("".join(text.split()))


@mcp.tool()
def count_chars(text: str) -> str:
    """글의 글자 수를 센다. 글자 수를 물을 때 쓴다 (예: 이 글 몇 자야, 300자 안에 들어와?).

    text: 글자 수를 셀 글 전체. 줄이거나 고치지 말고 그대로 넣는다.
    공백 포함(띄어쓰기와 줄바꿈도 한 자로 센다)과 공백 제외 두 숫자를 함께 돌려준다.
    """
    with_space, without_space = count(text)
    return f"공백 포함 {with_space}자, 공백 제외 {without_space}자"


def check() -> None:
    assert count("안녕하세요") == (5, 5)
    assert count("안녕 하세요") == (6, 5)
    assert count("한 줄\n두 줄") == (7, 4)  # 줄바꿈 한 자
    assert count("한 줄\r\n두 줄") == (7, 4)  # 윈도우 줄바꿈도 한 자
    assert count("") == (0, 0)
    assert count(normalize("NFD", "한글")) == (2, 2)  # 자모가 나뉜 글도 글자 수는 같다
    assert count_chars("가 나") == "공백 포함 3자, 공백 제외 2자"
    sys.stdout.reconfigure(encoding="utf-8")
    print("점검 통과")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        mcp.run()

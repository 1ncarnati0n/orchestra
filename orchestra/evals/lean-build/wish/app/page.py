"""주문 화면."""
from pathlib import Path

HTML = Path(__file__).parent.parent / "templates" / "order.html"


def render(today):
    return HTML.read_text()

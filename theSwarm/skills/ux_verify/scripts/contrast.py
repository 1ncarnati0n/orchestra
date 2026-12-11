#!/usr/bin/env python3
"""WCAG 2.x 대비 비율 계산.

사용:
  contrast.py FG BG            # 예: contrast.py 8a8f98 ffffff
  contrast.py FG BG --alpha A  # 투명도 A(0~1)의 FG를 BG 위에 섞은 실제 색으로 계산

출력: 비율과 기준 통과 여부 (글자 4.5 · 큰 글자 3 · 비텍스트 3).
"""
import sys


def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise SystemExit(f"hex 색이 아님: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    fg, bg = hex_rgb(argv[0]), hex_rgb(argv[1])
    if "--alpha" in argv:
        a = float(argv[argv.index("--alpha") + 1])
        fg = tuple(round(a * f + (1 - a) * b) for f, b in zip(fg, bg))
    l1, l2 = sorted((lum(fg), lum(bg)), reverse=True)
    r = (l1 + 0.05) / (l2 + 0.05)
    mark = lambda ok: "통과" if ok else "미달"
    print(f"실제 글자색 #{''.join(f'{c:02x}' for c in fg)} / 바탕 #{''.join(f'{c:02x}' for c in bg)}")
    print(f"대비 {r:.2f}:1 · 글자 4.5 {mark(r >= 4.5)} · 큰 글자 3 {mark(r >= 3)} · 비텍스트(1.4.11) 3 {mark(r >= 3)}")


if __name__ == "__main__":
    main(sys.argv[1:])

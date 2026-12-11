#!/usr/bin/env python3
"""WCAG 2.x 대비 비율 계산.

사용:
  contrast.py FG BG            # 예: contrast.py 8a8f98 ffffff
  contrast.py FG BG --alpha A  # 투명도 A(0~1)의 FG를 BG 위에 섞은 실제 색으로 계산

출력: 비율과 기준 통과 여부 (글자 4.5 · 큰 글자 3 · 비텍스트 3).
"""
import argparse


def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or any(c not in "0123456789abcdefABCDEF" for c in h):
        raise SystemExit(f"hex 색이 아님: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def alpha(v):
    a = float(v)
    if not 0 <= a <= 1:
        raise argparse.ArgumentTypeError(f"0~1 사이여야 함: {v}")
    return a


def main(argv=None):
    ap = argparse.ArgumentParser(description="WCAG 2.x 대비 비율 계산")
    ap.add_argument("fg", help="글자 · 전경색 hex (예: 8a8f98)")
    ap.add_argument("bg", help="바탕색 hex (예: ffffff)")
    ap.add_argument("--alpha", type=alpha, help="전경색 투명도 0~1. 바탕과 섞은 실제 색으로 계산")
    args = ap.parse_args(argv)
    fg, bg = hex_rgb(args.fg), hex_rgb(args.bg)
    if args.alpha is not None:
        fg = tuple(round(args.alpha * f + (1 - args.alpha) * b) for f, b in zip(fg, bg))
    l1, l2 = sorted((lum(fg), lum(bg)), reverse=True)
    r = (l1 + 0.05) / (l2 + 0.05)
    mark = lambda ok: "통과" if ok else "미달"
    print(f"실제 글자색 #{''.join(f'{c:02x}' for c in fg)} / 바탕 #{''.join(f'{c:02x}' for c in bg)}")
    print(f"대비 {r:.2f}:1 · 글자 4.5 {mark(r >= 4.5)} · 큰 글자 3 {mark(r >= 3)} · 비텍스트(1.4.11) 3 {mark(r >= 3)}")


if __name__ == "__main__":
    main()

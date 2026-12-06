#!/usr/bin/env python3
"""Design tokens -> CSS: tokens.json (HSL colours for light/dark, radius, font) becomes shadcn/ui-style CSS variables
(:root + .dark) and a Tailwind v4 @theme block. Fails if a text/background pair is under WCAG AA (4.5:1).
usage: build_tokens.py <tokens.json> <out.css>   (MIT)"""
import colorsys
import json
import sys


def rgb(hsl):
    h, s, l = [float(x.rstrip("%")) for x in hsl.split()]
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
    return r, g, b


def lum(c):
    def ch(v):
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(rgb(a)), lum(rgb(b))), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def build(t):
    probs, css = [], []
    for mode, sel in (("light", ":root"), ("dark", ".dark")):
        c = t["colors"][mode]
        for fg, bg in t.get("pairs", []):
            r = contrast(c[fg], c[bg])
            if r < 4.5:
                probs.append("%s: %s on %s is %.2f:1 (< 4.5)" % (mode, fg, bg, r))
        body = "".join("  --%s: %s;\n" % (k, v) for k, v in c.items())
        if mode == "light":
            body += "  --radius: %s;\n" % t["radius"]
        css.append("%s {\n%s}\n" % (sel, body))
    theme = "".join("  --color-%s: hsl(var(--%s));\n" % (k, k) for k in t["colors"]["light"])
    css.append("@theme inline {\n%s  --radius-lg: var(--radius);\n  --font-sans: %s;\n}\n" % (theme, t["font"]))
    return "\n".join(css), probs


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    css, probs = build(json.load(open(a[0])))
    for p in probs:
        print("PROBLEM " + p)
    if probs:
        print("TOKENS FAIL")
        sys.exit(1)
    open(a[1], "w").write(css)
    print("TOKENS OK %d bytes of CSS" % len(css))

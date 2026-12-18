"""Wrap a PNG in a self-contained SVG, preserving its aspect ratio."""
import argparse
import base64
from html import escape
from pathlib import Path
import struct


def layout(png, title, width, height):
    if not png.startswith(b"\x89PNG\r\n\x1a\n") or png[12:16] != b"IHDR":
        raise ValueError("Expected a PNG")
    w, h = struct.unpack(">II", png[16:24])
    if min(w, h, width, height) <= 0 or not title.strip():
        raise ValueError("Invalid dimensions or title")
    font = min(width * .074, height * .07, width * .86 / len(title))
    scale = min(.9 * width / w, .79 * height / h)
    x, y = (width-w*scale)/2, .56*height-h*scale/2
    data = base64.b64encode(png).decode("ascii")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="#f6f2ea"/>
<text x="50%" y="11%" font-size="{font}" font-weight="600" text-anchor="middle" font-family="sans-serif" fill="#143a35">{escape(title)}</text>
<image x="{x}" y="{y}" width="{w*scale}" height="{h*scale}" href="data:image/png;base64,{data}"/>
</svg>'''


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("png", type=Path)
    p.add_argument("title")
    p.add_argument("width", type=int)
    p.add_argument("height", type=int)
    args = p.parse_args()
    print(layout(args.png.read_bytes(), args.title, args.width, args.height))

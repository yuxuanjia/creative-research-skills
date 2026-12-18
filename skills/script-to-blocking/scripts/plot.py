"""Render a sequence of overhead stage diagrams."""
import csv
from html import escape
import sys


def plot(rows):
    cues = {}
    for row in rows:
        cue, role = row["cue"].strip(), row["role"].strip()
        xy = tuple(float(row[k]) for k in ("x", "y"))
        if not cue or not role or not all(0 <= n <= 100 for n in xy):
            raise ValueError("Expected cue, role and coordinates between 0 and 100")
        if cue in cues and cue != next(reversed(cues)):
            raise ValueError("Keep each cue together and use unique cue labels")
        moves = cues.setdefault(cue, {})
        if role in moves:
            raise ValueError("Duplicate role in cue")
        moves[role] = (40 + xy[0]*4, 234 - xy[1]*1.8)
    if not cues:
        raise ValueError("No cues")
    result = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 {285*len(cues)}" font-family="sans-serif" font-size="13">']
    cast = {}
    for i, (cue, moves) in enumerate(cues.items()):
        result.append(f'<g transform="translate(0 {285*i})"><rect width="480" height="285" fill="#faf7ef"/><text x="20" y="24">{i+1:02} · {escape(cue)}</text><rect x="40" y="54" width="400" height="180" stroke="#9cafa9" fill="#fff"/><text x="240" y="268" text-anchor="middle">AUDIENCE · 观众席</text>')
        for role, (x, y) in moves.items():
            if role in cast:
                a, b = cast[role]
                result.append(f'<path d="M{a} {b} L{x} {y}" stroke="#c85232" stroke-width="2" stroke-dasharray="5 3"/>')
        cast.update(moves)
        for role, (x, y) in cast.items():
            color = "#b64527" if role in moves else "#225952"
            result.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/><text x="{x}" y="{y-11}" text-anchor="middle">{escape(role)}</text>')
        result.append("</g>")
    return "\n".join(result + ["</svg>"])


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as src:
        print(plot(csv.DictReader(src)))

"""Lay out the C++ sources of step 0 as ASCII art without changing a single token.

The sources of `material/0.initialization/required_files` must be badly
indented, so that the first `pre-commit run` of the pre-commit chapter has
something to fix. They are drawn on the splinart theme: rings for the circles,
waves for the splines.

Usage, from the root of the repository:

    python3 tools/ascii_art.py                     # redraw every file of step 0 in place
    python3 tools/ascii_art.py <src> <dst> <shape> # draw one file (shape: ring, wave or line)

Only whitespace changes: every token keeps its text and its order, so the
program compiles to the same code and draws the same image. The script checks
it before writing. Preprocessor lines, comments that stand on their own line at
namespace level and `// clang-format off/on` regions are kept as they are; every
run of code between them is drawn as one shape.

After a run, check that clang-format with
`material/3.pre-commit/required_files/.clang-format` gives back clean code and
that `auto unused = 4;` still stands alone on its line once formatted.
"""

import math
import re
import sys
from pathlib import Path

STEP0 = Path(__file__).resolve().parent.parent / "material" / "0.initialization" / "required_files"
FILES = {
    "include/splinart/build_img.hpp": "ring",
    "include/splinart/imshow.hpp": "ring",
    "include/splinart/shapes.hpp": "ring",
    "include/splinart/spline.hpp": "wave",
    "src/command_line.cpp": "ring",
    "src/shapes.cpp": "ring",
    "examples/circle.cpp": "ring",
    "tests/main.cpp": "ring",
    "tests/test_circle.cpp": "ring",
    "tests/test_image.cpp": "ring",
    "tests/test_spline.cpp": "wave",
}

PUNCT = sorted(
    """>>= <<= ->* ... :: -> ++ -- << >> <= >= == != && || += -= *= /= %= &= |= ^= .* ## { } [ ] ( ) ; : , . ? ~ ! + - * / % ^ & | = < > #""".split(),
    key=len,
    reverse=True,
)
TOKEN = re.compile(
    r"""
    (?P<comment>//[^\n]*|/\*.*?\*/)
  | (?P<string>(?:u8|u|U|L)?"(?:\\.|[^"\\\n])*")
  | (?P<char>(?:u8|u|U|L)?'(?:\\.|[^'\\\n])*')
  | (?P<number>\.?\d(?:[eEpP][+-]|[\w.'])*)
  | (?P<ident>[A-Za-z_]\w*)
  | (?P<punct>"""
    + "|".join(re.escape(p) for p in PUNCT)
    + r""")
    """,
    re.VERBOSE | re.DOTALL,
)


def tokenize(text):
    """Return a list of (kind, text, starts_line) items.

    kind is "line" for a verbatim line (preprocessor, blank line, comment alone
    on its line), otherwise the token kind.
    """
    items, i, depth = [], 0, 0
    stack = []  # one entry per open brace: True for a namespace body
    line_start = True
    while i < len(text):
        c = text[i]
        if c == "\n":
            if line_start:  # blank line: kept as a gap inside a shape
                last = next((t[1] for t in reversed(items) if t[0] not in ("line", "blank")), ";")
                if depth == 0 and (last in (";", "{", "}") or last.startswith("//") or items[-1][0] == "line"):
                    items.append(("line", "", True))
                elif last in (";", "{", "}") or last.startswith("//"):
                    items.append(("blank", "", True))
            line_start, i = True, i + 1
            continue
        if c in " \t\r":
            i += 1
            continue
        if line_start and c == "#":
            j = i
            while True:
                k = text.find("\n", j)
                k = len(text) if k < 0 else k
                if text[k - 1] == "\\":
                    j = k + 1
                    continue
                break
            items.append(("line", text[i:k], True))
            i, line_start = k + 1, True
            continue
        if line_start and text.startswith("// clang-format off", i):
            k = text.find("// clang-format on", i)
            k = text.find("\n", k)
            k = len(text) if k < 0 else k
            for line in text[i:k].split("\n"):
                items.append(("line", line.strip() if not line.strip() else line, True))
            i, line_start = k + 1, True
            continue
        m = TOKEN.match(text, i)
        if not m:
            raise ValueError(f"cannot tokenize at {text[i:i + 30]!r}")
        kind, tok = m.lastgroup, m.group()
        if kind == "comment" and line_start and depth == 0:
            items.append(("line", tok, True))
        else:
            items.append((kind, tok, line_start))
            if tok == "{":
                prev = [t[1] for t in items[:-1] if t[0] not in ("line", "blank")][-2:]
                is_ns = "namespace" in prev
                stack.append(is_ns)
                depth += 0 if is_ns else 1
            elif tok == "}":
                depth -= 0 if stack.pop() else 1
        i, line_start = m.end(), False
    return items


# ----------------------------------------------------------------------- shapes
def ring(s, longest=0):
    """Ring of outer radius s rows; characters are twice as tall as wide."""
    rows = []
    inner = max(0.0, min(0.55 * s, s - (longest + 2) / 2))
    for y in range(-s, s + 1):
        wo = 2 * math.sqrt(max(s * s - y * y, 0))
        wi = 2 * math.sqrt(max(inner * inner - y * y, 0))
        row = [abs(x + 0.5) <= wo and abs(x + 0.5) >= wi for x in range(-int(2 * s) - 1, int(2 * s) + 1)]
        rows.append(row)
    return rows


def wave(s, longest=0):
    """One and a half periods of a sine band: a spline drawn in sand."""
    width = int(7 * s)
    amp = 1.3 * s
    thick = max(3, int(0.7 * s))
    height = int(2 * amp + thick + 1)
    rows = []
    for r in range(height):
        row = []
        for x in range(width):
            center = amp + thick / 2 + amp * math.sin(3 * math.pi * x / width)
            row.append(abs(r - center) <= thick / 2)
        rows.append(row)
    return rows


SHAPES = {"ring": ring, "wave": wave}


def runs_of(row):
    """The (start, end) columns of each stretch of True in row."""
    out, start = [], None
    for x, on in enumerate(row + [False]):
        if on and start is None:
            start = x
        elif not on and start is not None:
            out.append((start, x))
            start = None
    return out


# ---------------------------------------------------------------------- packing
def pack(tokens, mask):
    """Place tokens in the runs of mask. Return the lines, or None if it overflows."""
    lines, t = [], 0
    for row in mask:
        cells = {}
        force_break = False
        for a, b in runs_of(row):
            if t >= len(tokens) or force_break:
                break
            placed, width = [], 0
            while t < len(tokens):
                kind, tok, own_line = tokens[t]
                if kind == "blank":
                    if not placed and not cells:
                        t += 1  # this row stays empty
                    force_break = True
                    break
                need = len(tok) + (1 if placed else 0)
                if own_line and kind == "comment" and (placed or cells):
                    force_break = True  # a comment alone on its line starts a new row
                    break
                if placed and width + need > b - a:
                    break
                placed.append(tok)
                width += need
                t += 1
                if kind == "comment":  # nothing may follow a // comment on its line
                    force_break = True
                    break
                if not placed or width >= b - a:
                    break
            if not placed:
                continue
            # justify: spread the spare columns between the tokens
            spare = max(b - a - width, 0)
            gaps = len(placed) - 1
            col = a
            for k, tok in enumerate(placed):
                cells[col] = tok
                col += len(tok)
                if k < gaps:
                    col += 1 + spare // gaps + (1 if k < spare % gaps else 0)
        line = ""
        for col in sorted(cells):
            tok = cells[col]
            if len(line) >= col and line:
                line += " "
            else:
                line = line.ljust(col)
            line += tok
        lines.append(line.rstrip())
    if t < len(tokens):
        return None
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return lines


def glue(tokens):
    """Keep `::` stuck to its neighbours: clang-format does not remove a space before it."""
    out = []
    for kind, tok, own in tokens:
        if out and kind == "comment" and not own:
            k, t, o = out[-1]
            out[-1] = ("comment", t + " " + tok, o)
        elif out and (tok == "::" or out[-1][1].endswith("::")) and kind != "comment" and out[-1][0] != "comment":
            k, t, o = out[-1]
            out[-1] = (k, t + tok, o)
        else:
            out.append((kind, tok, own))
    return out


def draw(tokens, shape):
    """Draw tokens as the smallest shape they fit in; a short run stays on one line."""
    tokens = glue(tokens)
    if shape == "line" or sum(len(t[1]) + 1 for t in tokens) < 160:
        return [" ".join(t[1] for t in tokens)]
    make = SHAPES[shape]
    longest = max(len(t[1]) for t in tokens if t[0] != "comment")
    s = 3
    while True:
        lines = pack(tokens, make(s, longest))
        if lines is not None:
            return lines
        s += 1


def render(text, shape):
    """Draw every run of code of text as one shape."""
    out, chunk = [], []
    for item in tokenize(text) + [("line", None, True)]:
        if item[0] == "line":
            if chunk:
                out.extend(draw(chunk, shape))
                chunk = []
            if item[1] is not None:
                out.append(item[1])
        else:
            chunk.append(item)
    return "\n".join(out).rstrip("\n") + "\n"


def code_tokens(text):
    """The words of the code, whitespace ignored: equal before and after drawing."""
    code = " ".join(t[1] for t in tokenize(text) if t[0] != "blank")
    return code.replace("::", " :: ").split()


def draw_file(src, dst, shape):
    text = Path(src).read_text()
    art = render(text, shape)
    if code_tokens(art) != code_tokens(text):
        sys.exit(f"{src}: drawing it would change the code")
    Path(dst).write_text(art)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        draw_file(*sys.argv[1:4])
    elif len(sys.argv) == 1:
        for name, shape in FILES.items():
            draw_file(STEP0 / name, STEP0 / name, shape)
    else:
        sys.exit(__doc__)

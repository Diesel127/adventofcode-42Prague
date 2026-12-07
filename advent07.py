import re
import sys
from fractions import Fraction


def solve(text, target="SHOVEL"):
    rules = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            rules[m[1]] = ("at", int(m[2]), int(m[3]))
        elif m := re.fullmatch(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            rules[m[1]] = ("from", int(m[2]), int(m[3]), m[4])
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            rules[m[1]] = ("between", m[2], m[3])
        else:
            raise ValueError(f"Unknown line: {line}")

    memo = {}

    def pos(name):  # итеративно, чтобы длинные цепочки не упирались в лимит рекурсии
        stack = [name]
        while stack:
            cur = stack[-1]
            if cur in memo:
                stack.pop()
                continue
            r = rules[cur]
            deps = [] if r[0] == "at" else [r[3]] if r[0] == "from" else [r[1], r[2]]
            missing = [d for d in deps if d not in memo]
            if missing:
                stack.extend(missing)
                continue
            if r[0] == "at":
                memo[cur] = (Fraction(r[1]), Fraction(r[2]))
            elif r[0] == "from":
                x, y = memo[r[3]]
                memo[cur] = (x + r[1], y + r[2])
            else:
                (x1, y1), (x2, y2) = memo[r[1]], memo[r[2]]
                memo[cur] = ((x1 + x2) / 2, (y1 + y2) / 2)
            stack.pop()
        return memo[name]

    x, y = pos(target)
    fmt = lambda v: str(v.numerator) if v.denominator == 1 else str(float(v))
    return f"{fmt(x)},{fmt(y)}"


if __name__ == "__main__":
    print(solve(open(sys.argv[1] if len(sys.argv) > 1 else "input.txt").read()))
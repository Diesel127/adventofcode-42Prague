import requests


def count_twisted_squares(grid: list[str]) -> int:
    trees = [
        (r, c)
        for r, row in enumerate(grid)
        for c, cell in enumerate(row)
        if cell == '#'
    ]

    tree_set = set(trees)
    squares = set()

    for i, (r1, c1) in enumerate(trees):
        for j in range(i + 1, len(trees)):
            r2, c2 = trees[j]

            dr = r2 - r1
            dc = c2 - c1

            # Rotate the vector by 90 degrees
            for nr, nc in [(-dc, dr), (dc, -dr)]:
                p3 = (r1 + nr, c1 + nc)
                p4 = (r2 + nr, c2 + nc)

                if p3 in tree_set and p4 in tree_set:
                    square = frozenset({
                        (r1, c1),
                        (r2, c2),
                        p3,
                        p4
                    })

                    squares.add(square)

    return len(squares)


def count_squares(grid: list[str]) -> int:
    rows = len(grid)
    cols = len(grid[0])

    count = 0

    for r in range(rows):
        for c1 in range(cols):
            if grid[r][c1] != '#':
                continue

            for c2 in range(c1 + 1, cols):
                if grid[r][c2] != '#':
                    continue

                side = c2 - c1

                if r + side >= rows:
                    continue

                if (grid[r + side][c1] == '#' and
                        grid[r + side][c2] == '#'):
                    count += 1

    return count


url = "https://adventofcode.com/2026/day/3/input"

response = requests.get(
    url,
    cookies={"session": "your_session_cookie"}
)

response.raise_for_status()

data = response.text.strip().splitlines()

print(count_squares(data))
print(count_twisted_squares(data))

fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

inpt = []
with open(fileName) as f:
    inpt = list(map(str.strip, f))


grid = [[*row] for row in inpt]

m, n = len(grid), len(grid[0])

sr, sc = next((r, c) for r in range(m) for c in range(n) if grid[r][c] == '^')

OBSTACLES = {(r, c) for r in range(m) for c in range(n) if grid[r][c] == '#'}


def helper_step(r: int, c: int, d: int) -> tuple[int, int]:
    match d:
        case 0:
            return (r - 1, c)
        case 1:
            return (r, c + 1)
        case 2:
            return (r + 1, c)
        case 3:
            return (r, c - 1)
    return (-1, -1)

def step(r: int, c: int, d: int) -> tuple[int, int, int]:
    nr, nc = helper_step(r, c, d)
    if (nr, nc) in OBSTACLES:
        return (r, c, (d + 1) & 0b11)
    return (nr, nc, d)

# seen: [m][n]uint4
seen = [[0] * n for _ in range(m)]

r, c, d = sr, sc, 0

while 0 <= r < m and 0 <= c < n and (seen[r][c] & (1 << d)) == 0:
    seen[r][c] |= 1 << d
    r, c, d = step(r, c, d)

print(
    sum(x > 0 for row in seen for x in row)
)
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

inpt = []
with open(fileName) as f:
    inpt = list(map(str.strip, f))

M, N = len(inpt), len(inpt[0])
SR, SC = next((r, c) for r in range(M) for c in range(N) if inpt[r][c] == '^')
OBSTACLES = {(r, c) for r in range(M) for c in range(N) if inpt[r][c] == '#'}

def step(r: int, c: int, d: int, obstacles: set[tuple[int, int]]) -> tuple[int, int, int]:
    nr, nc = [(r-1, c), (r, c+1), (r+1, c), (r, c-1)][d]
    return (r, c, (d + 1) & 0b11) if (nr, nc) in obstacles else (nr, nc, d)

def check_loop(obstacles: set[tuple[int, int]]) -> bool:
    seen = [[0] * N for _ in range(M)]
    r, c, d = SR, SC, 0
    while 0 <= r < M and 0 <= c < N and (seen[r][c] & (1 << d)) == 0:
        seen[r][c] |= 1 << d
        r, c, d = step(r, c, d, obstacles)
    return 0 <= r < M and 0 <= c < N

path = [[0] * N for _ in range(M)]
r, c, d = SR, SC, 0
while 0 <= r < M and 0 <= c < N and (path[r][c] & (1 << d)) == 0:
    path[r][c] |= 1 << d
    r, c, d = step(r, c, d, OBSTACLES)

ans = 0
for br in range(M):
    for bc in range(N):
        if (br, bc) not in OBSTACLES and path[br][bc]:
            ans += check_loop(OBSTACLES | {(br, bc)})

print(ans)
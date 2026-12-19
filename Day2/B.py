inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

inc = lambda v: all(a < b for a, b in zip(v, v[1:]))
dec = lambda v: all(a > b for a, b in zip(v, v[1:]))

def first(v: list[int], mn: int, mx: int) -> int:
    for i in range(len(v) - 1):
        if not (mn <= v[i+1] - v[i] <= mx):
            return i
    return -1

def solve(v: list[int], mn: int, mx: int) -> bool:
    idx = first(v, mn, mx)
    return idx == -1 \
        or first(v[:idx] + v[idx+1:], mn, mx) == -1 \
        or first(v[:idx+1] + v[idx+2:], mn, mx) == -1

ans = 0
for line in inpt:
    arr = list(map(int, line.split()))
    ans += solve(arr, 1, 3) or solve(arr, -3, -1)

print(ans)
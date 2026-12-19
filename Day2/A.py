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


ans = 0
for line in inpt:
    arr = list(map(int, line.split()))
    if inc(arr):
        gap = max(b - a for a,b in zip(arr, arr[1:]))
        if gap <= 3: ans += 1
    elif dec(arr):
        gap = max(a - b for a,b in zip(arr, arr[1:]))
        if gap <= 3: ans += 1

print(ans)

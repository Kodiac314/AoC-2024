fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

inpt = []
with open(fileName) as f:
    inpt = list(map(str.strip, f))


ans = 0
for line in inpt:
    str_key, str_vals = line.split(':')
    key = int(str_key)
    vals = list(map(int, str_vals.split()))

    ok = False

    n = len(vals) - 1
    for mask in range(1 << n):
        tot = vals[0]
        for i in range(n):
            if (mask >> i) & 1:
                tot += vals[i+1]
            else:
                tot *= vals[i+1]
        if tot == key:
            ok = True
            ans += key
            break

    if ok: continue

    def dfs(i: int, state: int) -> bool:
        if state > key:
            return False
        if i == len(vals):
            return state == key
        v = vals[i]
        return dfs(i+1, state + v) or dfs(i+1, state * v) or dfs(i+1, int(f"{state}{v}"))

    if dfs(1, vals[0]):
        ans += key

print(ans)
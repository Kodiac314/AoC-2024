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

    n = len(vals) - 1
    for mask in range(1 << n):
        tot = vals[0]
        for i in range(n):
            if (mask >> i) & 1:
                tot += vals[i+1]
            else:
                tot *= vals[i+1]
        if tot == key:
            ans += key
            break

print(ans)
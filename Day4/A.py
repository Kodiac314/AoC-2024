inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

ans = 0

# Horizontal + Backwards
for row in inpt:
    ans += row.count('XMAS')
    ans += row.count('SAMX')

# Vertical + Backwards
for col in map(lambda c: ''.join(c), zip(*inpt)):
    ans += col.count('XMAS')
    ans += col.count('SAMX')

# Diagnol \
m, n = len(inpt), len(inpt[0])
for d in range(n):
    dia = ''.join(inpt[i][i+d] for i in range(min(m, n - d)))
    ans += dia.count('XMAS')
    ans += dia.count('SAMX')
for d in range(1, m):
    dia = ''.join(inpt[i+d][i] for i in range(min(n, m - d)))
    ans += dia.count('XMAS')
    ans += dia.count('SAMX')

# Diagnol /
for d in range(n):
    dia = ''.join(inpt[i][d-i] for i in range(min(m, d + 1)))
    ans += dia.count('XMAS')
    ans += dia.count('SAMX')
for d in range(1, m):
    dia = ''.join(inpt[d+i][n-1-i] for i in range(min(n, m - d)))
    ans += dia.count('XMAS')
    ans += dia.count('SAMX')

print(ans)
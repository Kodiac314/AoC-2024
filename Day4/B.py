inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

ans = 0
m, n = len(inpt), len(inpt[0])

for r in range(1, m-1):
    for c in range(1, n-1):
        cond1 = inpt[r][c] == 'A'
        cond2a = inpt[r-1][c-1] == 'M' and inpt[r+1][c+1] == 'S'
        cond2b = inpt[r-1][c-1] == 'S' and inpt[r+1][c+1] == 'M'
        cond3a = inpt[r-1][c+1] == 'M' and inpt[r+1][c-1] == 'S'
        cond3b = inpt[r-1][c+1] == 'S' and inpt[r+1][c-1] == 'M'

        ans += cond1 and (cond2a or cond2b) and (cond3a or cond3b)

print(ans)
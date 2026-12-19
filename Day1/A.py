inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

A = []
B = []
for line in inpt:
    a, b = map(int, line.split())
    A.append(a)
    B.append(b)

A.sort()
B.sort()

ans = 0
for a, b in zip(A, B):
    ans += abs(a - b)

print(ans)
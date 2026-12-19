inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

ans = 0
for line in inpt:
    for part in line.split('mul(')[1:]:
        try:
            part = part[:part.find(')')]
            a, b = map(int, part.split(','))
            ans += a * b
        except:
            pass

print(ans)
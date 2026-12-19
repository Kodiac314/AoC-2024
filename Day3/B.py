inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

allow = {
    'd': 'o', 'o':'n(', 'n':"'", "'":'t', 't':'(',
    'm':'u', 'u':'l', 'l':'(',
    '(':'0123456789',
    ',':'0123456789'
}
for i in range(10): allow[str(i)] = ',0123456789'

ans = 0
for line in [''.join(inpt)]:
    do = True
    buffer: list[str] = []
    for ch in line:
        if ch == ')':
            instr = ''.join(buffer) + ')'

            if instr == 'do()':
                do = True
            elif instr == "don't()":
                do = False
            elif do:
                try:
                    assert instr[:3] == 'mul'
                    a, b = map(int, instr[4:-1].split(','))
                    ans += a * b
                except:
                    pass

            buffer = []
            continue
        elif not buffer:
            if ch in 'md':
                buffer.append(ch)
            continue
        elif ch in allow[buffer[-1]]:
            buffer.append(ch)
        else:
            buffer = []

print(ans)
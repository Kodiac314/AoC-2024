fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

topo = []
updates = []
with open(fileName) as f:
    t = f.read().strip().split('\n\n')
    topo = list(map(
        lambda x: list(map(int, x.split('|'))),
        t[0].split('\n'))
    )
    updates = list(map(
        lambda x: list(map(int, x.split(','))),
        t[1].split('\n'))
    )

from collections import defaultdict

adj = defaultdict(list)
for (u, v) in topo:
    adj[u].append(v)

ans = 0
for line in updates:
    before = []
    for u in line:
        if any(v in before for v in adj[u]):
            ok = False
            break
        before.append(u)
    else:
        ans += line[len(line) // 2]

print(ans)
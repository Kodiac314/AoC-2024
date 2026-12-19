fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

topo: list[list[int]] = []
updates: list[list[int]] = []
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

from collections import defaultdict, deque

adj: defaultdict[int, list[int]] = defaultdict(list)
for (u, v) in topo:
    adj[u].append(v)

ans: int = 0
for line in updates:

    before: list[int] = []
    for u in line:
        if any(v in before for v in adj[u]):
            break
        before.append(u)
    else:
        continue

    s = set(line)

    deg: defaultdict[int, int] = defaultdict(int)
    _adj: defaultdict[int, list[int]] = defaultdict(list)

    for u in s:
        for v in adj[u]:
            if v in s:
                deg[v] += 1
                _adj[u].append(v)

    q = deque([u for u in s if deg[u] == 0])
    ret: list[int] = []

    while q and len(ret) < len(line)//2 + 1:
        u = q.popleft()
        ret.append(u)
        for v in _adj[u]:
            deg[v] -= 1
            if deg[v] == 0:
                q.append(v)

    ans += ret[len(line) // 2]

print(ans)
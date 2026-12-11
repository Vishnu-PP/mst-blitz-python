import os


def solve(data):
    v = data.split()
    n = int(v[0])
    m = int(v[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    U = list(map(int, v[2::3]))
    V = list(map(int, v[3::3]))
    W = list(map(int, v[4::3]))
    order = sorted(range(m), key=W.__getitem__)
    parent = list(range(n))
    need = n - 1
    total = 0
    for e in order:
        a = U[e]
        while parent[a] != a:
            parent[a] = a = parent[parent[a]]
        b = V[e]
        while parent[b] != b:
            parent[b] = b = parent[parent[b]]
        if a != b:
            parent[a] = b
            total += W[e]
            need -= 1
            if not need:
                return total
    return -1


name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as f:
    ans = solve(f.read())
with open('/output/' + name[:-2] + 'out', 'w') as f:
    f.write(f'{ans}\n')

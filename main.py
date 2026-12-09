import os
import sys
from heapq import heappush, heappop


def solve(data):
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    q = int(next(it))

    eu = [0] * m
    ev = [0] * m
    ew = [0] * m
    for i in range(m):
        eu[i] = int(next(it))
        ev[i] = int(next(it))
        ew[i] = int(next(it))

    qs = [0] * q
    qt = [0] * q
    for i in range(q):
        qs[i] = int(next(it))
        qt[i] = int(next(it))

    # adjacency in CSR form
    start = [0] * (n + 1)
    for u in eu:
        start[u + 1] += 1
    for i in range(n):
        start[i + 1] += start[i]
    fill = start[:n]
    adj_to = [0] * m
    adj_w = [0] * m
    for i in range(m):
        u = eu[i]
        p = fill[u]
        adj_to[p] = ev[i]
        adj_w[p] = ew[i]
        fill[u] = p + 1

    # queries grouped by source: target -> query indexes
    by_src = {}
    for i in range(q):
        by_src.setdefault(qs[i], {}).setdefault(qt[i], []).append(i)

    out = [0] * q
    dist = [0] * n
    dist_stamp = [0] * n
    done_stamp = [0] * n
    stamp = 0

    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        stamp += 1
        st = stamp
        if s in targets:
            for i in targets.pop(s):
                out[i] = 0
        if not targets:
            continue
        heap = [(0, s)]
        dist[s] = 0
        dist_stamp[s] = st
        while heap and targets:
            d, u = pop(heap)
            if done_stamp[u] == st:
                continue
            done_stamp[u] = st
            hit = targets.pop(u, None)
            if hit is not None:
                for i in hit:
                    out[i] = d
                if not targets:
                    break
            for e in range(start[u], start[u + 1]):
                v = adj_to[e]
                if done_stamp[v] == st:
                    continue
                nd = d + adj_w[e]
                if dist_stamp[v] != st or nd < dist[v]:
                    dist[v] = nd
                    dist_stamp[v] = st
                    push(heap, (nd, v))
        for t in targets:
            for i in targets[t]:
                out[i] = -1

    return out


def main():
    if len(sys.argv) > 1:
        in_path = sys.argv[1]
        out_path = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        name = os.listdir('/input')[0]
        cid = name[:-3] if name.endswith('.in') else name
        in_path = os.path.join('/input', name)
        out_path = os.path.join('/output', cid + '.out')
    with open(in_path, 'rb') as f:
        data = f.read().split()
    out = solve(data)
    text = '\n'.join(map(str, out)) + '\n'
    if out_path:
        with open(out_path, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()

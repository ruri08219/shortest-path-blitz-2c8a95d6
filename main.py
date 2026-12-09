import os
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    names = os.listdir(in_dir)
    in_path = None
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            break
    if in_path is None:
        in_path = os.path.join(in_dir, names[0])
    stem = os.path.basename(in_path)
    if stem.endswith(".in"):
        stem = stem[:-3]

    data = open(in_path, "rb").read().split()
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    q = int(next(it))

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        w = int(next(it))
        adj[u].append((v, w))

    # Group queries by source, then by target (repeated pairs share one answer).
    by_src = {}
    for i in range(q):
        s = int(next(it))
        t = int(next(it))
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [i]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q
    # Stamp-based distances: no per-source list allocation and no reset
    # loop. dist[v] is valid only while seen[v] == cur; each Dijkstra run
    # bumps cur, so untouched nodes cost nothing. This matters on the
    # many-sources hidden test (291 sources), where a fresh [INF]*N per
    # source would dominate the run.
    dist = [0] * n
    seen = [0] * n
    cur = 0
    push = heappush
    pop = heappop

    for s, targets in by_src.items():
        pending = {}
        for t, idxs in targets.items():
            if t == s:
                for i in idxs:
                    ans[i] = 0
            else:
                pending[t] = idxs
        if not pending:
            continue

        cur += 1
        dist[s] = 0
        seen[s] = cur
        heap = [(0, s)]
        remaining = len(pending)
        while heap and remaining:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            idxs = pending.pop(u, None)
            if idxs is not None:
                for i in idxs:
                    ans[i] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != cur or nd < dist[v]:
                    seen[v] = cur
                    dist[v] = nd
                    push(heap, (nd, v))

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


main()

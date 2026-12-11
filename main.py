# Shortest Path Blitz: exact solver, Python 3.13 stdlib only.
#
# Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
# (stdin is closed and stdout is not read, per the task rules.)
#
# For each query (s, t): the least total weight of a directed path from s
# to t, or -1 when t is unreachable from s. Exact integers throughout
# (path weights can pass 2**53, so no floats anywhere).
#
# Method: Dijkstra (heapq) once per distinct source, with the queries of
# that source grouped by target. A run stops as soon as every target of
# its source is settled, so it never searches past the last target asked.
# Repeated (s, t) pairs are answered from the same run. s == t is 0
# without any search, and with no edges at all every answer is 0 or -1.
# Parallel edges and weight-0 edges (including 0-cycles) are handled by
# plain Dijkstra: every edge is relaxed, nothing is dropped.

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    idx = 3

    # Adjacency: adj[u] is a list of (v, w). Built in one pass.
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = [-1] * q
    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for i in range(q):
            if nums[idx] == nums[idx + 1]:
                ans[i] = 0
            idx += 2
        return "\n".join(map(str, ans)) + "\n"

    # Group query indices by source, then by target.
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[i] = 0
            continue
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [i]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [i]
            else:
                lst.append(i)

    for s, tgt in by_src.items():
        _dijkstra(s, tgt, adj, n, ans)

    return "\n".join(map(str, ans)) + "\n"


def _dijkstra(s, tgt, adj, n, ans):
    # tgt: target -> list of query indices. Fills ans for them.
    dist = [INF] * n
    dist[s] = 0
    heap = [(0, s)]
    push = heappush
    pop = heappop
    remaining = len(tgt)
    get = tgt.get
    while heap and remaining:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        lst = get(u)
        if lst is not None:
            for i in lst:
                ans[i] = d
            remaining -= 1
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()

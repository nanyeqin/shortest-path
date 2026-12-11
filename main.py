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
    # max_w is tracked so solve() can pick Dial's bucketed queue when
    # every weight is tiny (0, 1 or 2).
    adj = [[] for _ in range(n)]
    max_w = 0
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if w > max_w:
            max_w = w
        # Self-loops (u == v) are dropped: with non-negative weights a
        # self-loop can never improve any distance (d + w >= d), so it
        # only costs relax checks on the edge-graph tests.
        if u != v:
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
        if max_w <= 2:
            _dial(s, tgt, adj, n, ans, max_w)
        else:
            _dijkstra(s, tgt, adj, n, ans)

    return "\n".join(map(str, ans)) + "\n"


def _dial(s, tgt, adj, n, ans, cmax):
    # Dial's algorithm for tiny integer weights (0..cmax): a bucketed
    # queue instead of a binary heap. Distances only grow, and a
    # shortest path uses at most n-1 edges, so no distance passed
    # exceeds cmax * (n - 1); scanning forward over empty buckets is
    # bounded by that. Each relaxation is a plain list append, with no
    # heap push/pop and no tuple built per edge. `seen` guards against
    # re-processing a node pushed twice at the same distance, which
    # 0-weight edges make common.
    dist = [INF] * n
    dist[s] = 0
    seen = bytearray(n)
    buckets = {0: [s]}
    cur = 0
    remaining = len(tgt)
    get = tgt.get
    limit = cmax * n  # no shortest distance can pass cmax * (n - 1)
    while buckets and remaining:
        b = buckets.get(cur)
        while b is None:
            cur += 1
            if cur > limit:
                return
            b = buckets.get(cur)
        u = b.pop()
        if not b:
            del buckets[cur]
        if dist[u] != cur or seen[u]:
            continue
        seen[u] = 1
        lst = get(u)
        if lst is not None:
            for i in lst:
                ans[i] = cur
            remaining -= 1
            if not remaining:
                break
        for v, w in adj[u]:
            nd = cur + w
            if nd < dist[v]:
                dist[v] = nd
                lst2 = buckets.get(nd)
                if lst2 is None:
                    buckets[nd] = [v]
                else:
                    lst2.append(v)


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

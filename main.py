"""Fastest shortest-path solver (make.fun entry).

Reads the single case file from /input/<id>.in and writes one answer per
query to /output/<id>.out.  Queries are grouped by source; each distinct
source runs Dijkstra once (binary heap, exact integers) and stops as soon
as every target asked from that source is settled.  Standard library only.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = names[0]
    for n in names:
        if n.endswith(".in"):
            in_name = n
            break
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source: source -> {target: [answer positions]}
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    # tmark[t] == trun marks t as a still-unsettled target of this source,
    # so the hot loop tests one list slot instead of a dict lookup per pop.
    tmark = [0] * n
    run = 0
    trun = 0
    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        # s == t answers are 0 without any search.
        remaining = 0
        for t in list(targets):
            if t == s:
                for qi in targets[t]:
                    ans[qi] = 0
                del targets[t]
            else:
                remaining += 1
        if remaining == 0:
            continue
        if not adj[s]:
            continue
        run += 1
        trun += 1
        for t in targets:
            tmark[t] = trun
        dist[s] = 0
        seen[s] = run
        heap = [(0, s)]
        while heap and remaining:
            du, u = pop(heap)
            if seen[u] != run or du != dist[u]:
                continue
            if tmark[u] == trun:
                for qi in targets[u]:
                    ans[qi] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != run or nd < dist[v]:
                    seen[v] = run
                    dist[v] = nd
                    push(heap, (nd, v))

    out = "\n".join(str(a) for a in ans)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write(out)
        f.write("\n")


if __name__ == "__main__":
    main()

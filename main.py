"""Shortest Path Blitz — fast exact Dijkstra solver (Python 3.13, stdlib only).

Contract (kit RULES.txt): the program runs once per test case. It reads the
case from /input/<id>.in (the only file in /input) and writes one answer per
query line to /output/<id>.out. Standard input is closed and standard output
is not read, so this program never uses them.

Input:  N M Q, then M lines "u v w" (directed edge u->v, weight w), then
Q lines "s t".  Output: for each query the exact minimum total weight from
s to t, or -1 when t is unreachable. Weights are integers 0..10^12; path
totals can reach ~10^16, so all arithmetic is exact Python int, never float.

Speed: queries are grouped by distinct source and Dijkstra (heapq) runs once
per source, stopping as soon as every target of that source is settled.
Distances use version-stamped arrays so a new source costs O(1) setup
instead of a fresh O(N) list. Input is parsed with bytes.split + map(int).
"""

import os
import sys
from heapq import heappush, heappop


def solve(inpath, outpath):
    with open(inpath, "rb") as f:
        data = f.read().split()
    it = iter(map(int, data))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source; keep each query's original position.
    by_src = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, qi)]
        else:
            lst.append((t, qi))

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    mark = 0

    for s, qlist in by_src.items():
        # Distinct targets of this source -> query indices asking for them.
        targets = {}
        for t, qi in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        remaining = len(targets)

        mark += 1
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            hit = targets.get(u)
            if hit is not None:
                for qi in hit:
                    ans[qi] = d
                # One distinct target settled, whatever its query count.
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    heappush(heap, (nd, v))

    with open(outpath, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


def main():
    args = sys.argv[1:]
    if args:
        # Local use: main.py <infile> [<outfile>]
        inpath = args[0]
        outpath = args[1] if len(args) > 1 else "/dev/stdout"
        solve(inpath, outpath)
        return
    # Graded contract: exactly one case file in the input mount. The mount
    # is /input in the grader's containers and MAKEFUN_INPUT_DIR on the
    # process driver (grade-local); read the variable with the literal
    # path as fallback so the program resolves it on every driver.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(x for x in os.listdir(in_dir) if x.endswith(".in"))
    case = names[0]
    os.makedirs(out_dir, exist_ok=True)
    solve(os.path.join(in_dir, case),
          os.path.join(out_dir, case[:-3] + ".out"))


if __name__ == "__main__":
    main()

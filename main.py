"""Multi-source Dijkstra over up to 32 weighted directed road networks.

Reads the single /input/<id>.in file (stdin when run locally) and writes
one "reachable_count distance_sum" line per map to /output/<id>.out.
"""

import heapq
import os
import sys


def solve(data: bytes) -> str:
    # Parse every integer at once; the layout is fixed by the brief, so
    # no line handling is needed. Distances stay exact Python ints.
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
            pos += 3
            adj[u].append((v, w))
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heap.append((0, h))
        heapq.heapify(heap)
        while heap:
            d, u = heapq.heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if dist[v] < 0 or nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        count = 0
        total = 0
        for d in dist:
            if d >= 0:
                count += 1
                total += d
        out_lines.append(f"{count} {total}")
    return "\n".join(out_lines) + "\n"


def main() -> None:
    files = []
    if os.path.isdir("/input"):
        files = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if files:
        name = files[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", name[:-3] + ".out")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

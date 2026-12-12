"""Exact minimum spanning tree solver (Kruskal + union-find).

Reads the single graph file from /input/<id>.in and writes the exact MST
total weight (or -1 when the graph is disconnected) to /output/<id>.out.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and repeated edges may occur. A one-vertex graph
is connected with answer 0. The answer can exceed 2**63, so all
arithmetic is exact Python integers -- never floats.

Speed: the whole input is read as bytes and split once; all numbers are
converted with the C-level map(int, ...); edges are sorted as (weight, u,
v) triples with Timsort; union-find uses iterative path halving and union
by size with the find inlined in the main loop. The loop stops as soon as
n - 1 tree edges are taken. Standard library only, no network.
"""

import os


def main():
    names = os.listdir("/input")
    name = None
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        name = names[0]
    stem = name[:-3] if name.endswith(".in") else name

    with open("/input/" + name, "rb") as f:
        data = f.read().split()

    nums = list(map(int, data))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    if n == 1:
        total = 0
        connected = True
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: disconnected for sure,
        # so skip building and sorting the edge list entirely.
        total = 0
        connected = False
    else:
        # nums layout: [n, m, u0, v0, w0, u1, v1, w1, ...]
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        connected = taken == need

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(total if connected else -1))
        f.write("\n")


main()

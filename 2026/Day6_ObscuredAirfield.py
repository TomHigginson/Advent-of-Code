import argparse
from collections import defaultdict

def sort_key(x):
    """
    Sorts the instructions to be in order
    """
    return (0, int(x), "") if x.lstrip("-").isdigit() else (1, 0, x)

def candidate_shapes(n):
    """
    Finds the grid size
    """
    shapes = [(r, n // r) for r in range(1, n + 1) if n % r == 0]
    return sorted(shapes, key=lambda s: abs(s[0] - s[1]))

def neightbours(cell, R, C):
    """
    Finds the non-diagonal neighbours of each 
    input cell from the instructions
    """
    r, c = cell
    steps = ((-1, 0), (1, 0), (0, -1), (0, 1))
    return [(r + dr, c + dc) for dr, dc in steps if 0 <= r + dr < R and 0 <= c + dc < C]


def visit_order(adj, ids, complete):
    """
    Places lights in breadth-first order there is a 'complete' 
    node beside it. It starts at a corner which has two 'complete' nodes
    next to it (i.e. the outside of the square ones)
    """

    sign = 1 if complete else -1
    starts = sorted((sign * len(adj[i]), sort_key(i), i) for i in ids)
    order, seen = [], set()
    for _, _, start in starts:
        if start in seen:
            continue
        seen.add(start)
        queue = [start]
        for light in queue:
            for next in sorted(adj[light] - seen, key=sort_key):
                seen.add(next)
                queue.append(next)
        order += queue
    return order

def options(light, adj, pos, taken, R, C, complete):
    """
    Free cells available
    """
    placed = [pos[n] for n in adj[light] if n in pos]
    if placed:
        cells = set(neightbours(placed[0], R, C))
        for p in placed[1:]:
            cells &= set(neightbours(p, R, C))
    elif not pos:
        cells = {(r,c) for r in range((R+1) // 2) for c in range((C+1) // 2)}
    else:
        cells = {(r,c) for r in range(R) for c in range(C)}

    results = []
    for cell in sorted(cells - taken):
        have, room = len(adj[light]), len(neightbours(cell, R, C))
        if have == room or (not complete and have < room):
            results.append(cell)
    return iter(results)

def to_xy(rc, transform):
    """
    Turn a (row, collumn) into (x,y) using a transform [from orientation]
    """
    swap, sx, sy, tx, ty = transform
    r, c = rc
    u, v = (r, c) if swap else (c,r)
    return sx * u + tx, sy * v + ty

def orientation(pos, known):
    """
    Find the rotation and shift given for IDs 1, 2 and 3.
    Returns a function mapping a ID to (x,y).
    """

    first = next(iter(known))
    x0, y0 = known[first]
    for swap in (False,True):
        for sx in (1,-1):
            for sy in (1, -1):
                u0, v0 = to_xy(pos[first], (swap,sx,sy,0,0))
                transform = (swap, sx, sy,x0 - u0, y0- v0)
                if all(to_xy(pos[i], transform) == xy for i, xy in known.items()):
                    return transform
    return None


def untangle(adj, ids, R, C):
    """
    Place the lights in an R, by C grid so
    every stated connection joins orthogonally adjacent cells.
    """
    complete = sum(map(len, adj.values())) // 2 == 2 * R * C - R - C
    order = visit_order(adj, ids, complete)
    pos, taken = {}, set()

    tries = [options(order[0], adj, pos, taken, R, C, complete)]
    while tries:
        light = order[len(tries) - 1]
        if light in pos:
            taken.discard(pos.pop(light))
        cell = next(tries[-1], None)
        if cell is None:
            tries.pop()
            continue
        pos[light] = cell
        taken.add(cell)
        if len(tries) == len(order):
            return pos
        tries.append(options(order[len(tries)], adj, pos, taken, R, C, complete))

    return None

def main():
    """
    This is where the magic happens. This is python-callable
    """
    
    instructions = argparse.ArgumentParser(description="The manual to say where the lights are meant to go")
    instructions.add_argument("file", help="This should be a plain text file containing the lighting map")
    args = instructions.parse_args()

    adj = defaultdict(set)
    ids = set()

    with open(args.file, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            left, right = line.split("-", 1)
            a = left.strip()
            for b in right.split(","):
                b = b.strip()
                if b:
                    adj[a].add(b)
                    adj[b].add(a)
    ids = set(adj)
    edges = sum(map(len, adj.values())) // 2

    attempts = [ids]
    if all(i.isdigit() for i in ids):
        nums = [int(i) for i in ids]
        filled ={str(k) for k in range(min(nums), max(nums) + 1)}
        if filled != ids:
            attempts.append(filled)

    pos = None
    for ids in attempts:
        n = len(ids)
        shapes = sorted((2*n - r - n // r != edges, abs(r - n // r), r, n // r) for r in range(1, n+1) if n % r == 0)

        for _, _, R, C in shapes:
            pos = untangle(adj, ids, R, C)
            if pos: 
                break
        if pos:
            break

    
    grid = [[""]*C for _ in range(R)]
    for light, (r,c) in pos.items():
        grid[r][c] = light

    # width = max(len(i) for i in ids)
    # print(f"Grid({R} x {C}):")
    # for row in grid:
    #     print(" ".join(x.rjust(width) for x in row))

    mid_rows = [R // 2] if R % 2 else [R // 2 - 1, R // 2]
    mid_cols = [C // 2] if C % 2 else [C // 2 - 1, C // 2]
    middle = [grid[r][c] for r in mid_rows for c in mid_cols]

    if len(middle) == 1:
        print(f"\nThe Middle ID is (Part 1 solution): {middle[0]}")
    else:
        print(f"\nNo single middle cell; central lights (No single pt1 solution): {', '.join(middle)}")

    known = {}
    for item in ["1=47,30", "2=29,59", "3=56,35"]:
        light, xy = item.split("=")
        x, y = xy.split(",")
        known[light.strip()] = (int(x),int(y))
    transform = orientation(pos, known)
    x, y = to_xy(pos["2026"], transform)
    print(f"\nCoordinates of light 2026 (Part 2 solution): {x},{y}")
    

if __name__ == "__main__":
    main()


    
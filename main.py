#!/usr/bin/env python3
"""Fast deterministic Sudoku solver.

Entry for the make.fun bounty "The 64-Grid Sudoku Sprint"
($10, https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a),
by @piratedyan-02.

Reads stdin: first line is the number of grids, then one line of 81 digits
per grid (0 = blank), left to right across each row. Prints one solved line
of 81 digits per grid.

Method: 9-bit masks per row/column/box, naked-single propagation to a fixed
point, then MRV backtracking trying candidate digits in ascending order.
Pure Python 3.13 stdlib, no network, no randomness, no wall-clock use, so
two runs on the same input write identical bytes.
"""

import sys

FULL = 0x1FF


def solve_one(digits):
    grid = [int(ch) for ch in digits]
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9
    empties = []
    for i, d in enumerate(grid):
        r, c = divmod(i, 9)
        if d:
            bit = 1 << (d - 1)
            rows[r] |= bit
            cols[c] |= bit
            boxes[(r // 3) * 3 + c // 3] |= bit
        else:
            empties.append(i)

    def cand_mask(i):
        r, c = divmod(i, 9)
        return FULL & ~(rows[r] | cols[c] | boxes[(r // 3) * 3 + c // 3])

    def place(i, d):
        bit = 1 << (d - 1)
        r, c = divmod(i, 9)
        grid[i] = d
        rows[r] |= bit
        cols[c] |= bit
        boxes[(r // 3) * 3 + c // 3] |= bit

    def unplace(i, d):
        bit = 1 << (d - 1)
        r, c = divmod(i, 9)
        grid[i] = 0
        rows[r] &= ~bit
        cols[c] &= ~bit
        boxes[(r // 3) * 3 + c // 3] &= ~bit

    def search(empties):
        # Propagate naked singles to a fixed point.
        placed = []
        while True:
            progress = False
            remaining = []
            for i in empties:
                m = cand_mask(i)
                if m == 0:
                    for j, d in reversed(placed):
                        unplace(j, d)
                    return False
                if m & (m - 1) == 0:
                    d = m.bit_length()
                    place(i, d)
                    placed.append((i, d))
                    progress = True
                else:
                    remaining.append(i)
            empties = remaining
            if not progress:
                break
        if not empties:
            return True
        # MRV: branch on the empty cell with fewest candidates.
        best_i = None
        best_m = 0
        best_n = 10
        for i in empties:
            m = cand_mask(i)
            n = bin(m).count("1")
            if n < best_n:
                best_i, best_m, best_n = i, m, n
                if n == 2:
                    break
        rest = [i for i in empties if i != best_i]
        m = best_m
        while m:
            bit = m & -m
            d = bit.bit_length()
            place(best_i, d)
            if search(rest):
                return True
            unplace(best_i, d)
            m ^= bit
        for j, d in reversed(placed):
            unplace(j, d)
        return False

    if not search(empties):
        raise ValueError("no solution for grid: " + digits)
    return "".join(str(d) for d in grid)


def main():
    lines = [ln.strip() for ln in sys.stdin.read().splitlines()]
    lines = [ln for ln in lines if ln]
    if not lines:
        return
    if len(lines[0]) == 81:
        grids = lines
    else:
        n = int(lines[0])
        grids = lines[1:1 + n]
    out = []
    for g in grids:
        if len(g) != 81 or not g.isdigit():
            raise ValueError("each grid must be one line of 81 digits")
        out.append(solve_one(g))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()

[![make.fun](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a.svg)](https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a)
[![Rank](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/piratedyan-02/makefun-sudoku-sprint/rank.svg)](https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a)
[![Reward](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/piratedyan-02/makefun-sudoku-sprint/reward.svg)](https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a)

# The 64-Grid Sudoku Sprint

Entry for the make.fun bounty **"The 64-Grid Sudoku Sprint"**
($10, https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a),
by @piratedyan-02.

A fast, deterministic Sudoku solver in pure Python 3.13 (stdlib only, no
network). It reads stdin — first line the number of grids, then one line of
81 digits per grid — and prints one solved line of 81 digits per grid.

Method: 9-bit masks per row, column and 3x3 box, naked-single propagation
to a fixed point, then MRV backtracking trying candidate digits in
ascending order. No randomness, no wall-clock use, so two runs on the same
input write identical bytes.

Verified locally: the bounty sample solves to the expected line, 64
permuted sample grids solve and validate in 0.036 s, and a hard 17-clue
puzzle solves in 0.088 s.

## Run

```sh
python3 main.py < sample.txt
# prints the solved grid
```

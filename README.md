# 64-Maze Blitz — Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bal-mond/maze64-20261211/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bal-mond/maze64-20261211/reward.svg)](https://make.fun)

Exact shortest-path solver for batches of up to 64 grid mazes, written for
speed: **bidirectional level BFS over a flat bytearray grid with a wall
border**, Python 3.13 standard library only.

## Protocol

The entry reads `/input/<id>.in` and writes `/output/<id>.out`
(file I/O — stdin/stdout are not used). Input line 1 is `T` (1–64);
each maze has a `R C` line followed by `R` rows of `C` characters
(`.` open, `#` wall, `S` start, `E` exit). Output is one line per maze:
the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

## How it is fast

- Whole input read as bytes and split once; `S`/`E` found with
  C-level `bytes.find` while copying rows into the grid.
- Flat `bytearray` grid padded with a wall border, so neighbours are
  plain index arithmetic (`u-1`, `u+1`, `u-w`, `u+w`) with no bounds
  checks and no `(row, col)` tuples, dicts, or sets in the hot loop.
- The grid byte itself is the visited mark: `35` wall, `46` unvisited
  open, `1` reached from `S`, `2` reached from `E` — one lookup per
  neighbour instead of two.
- Bidirectional level BFS with two plain `int` lists, always expanding
  the smaller frontier (unrolled neighbour checks). This pays off
  most on open grids, rooms, and mazes where one end is shut in a
  small pocket — a one-sided search would walk the whole open area.
- Answers joined once and written in a single write.

## Verification

- All 3 kit public examples (`ex1-brief`, `ex2-edges`, `p1-practice`)
  pass exactly.
- Synthetic hidden-like packs (open grids, serpentine/spiral corridors,
  dense random walls, perfect/braided mazes, rooms with doors,
  unreachable pockets, edge traps: 2×2, 2×120, 120×2, diagonal-only,
  wrap-around and row-joining traps) all match an independent
  tuple-based BFS from `E`.
- Deterministic: repeated runs are byte-identical.
- Timing (local, wall incl. ~27 ms interpreter startup): practice test
  ~48 ms, 245k-cell open-grid pack ~53 ms, 305k-cell serpentine stress
  pack ~78 ms — all far under the 0.75 s per-test cap.

## License

0BSD — see [LICENSE](LICENSE).

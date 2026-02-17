# ViPR-SMP — Visual Pattern Reasoning for Synthetic Matrix Puzzles

A fully **original**, GitHub-ready Python project that generates and solves **synthetic 3×3 visual matrix puzzles** (Raven-like matrices, but **not** using RPM datasets/assets).

The solver is **explainable**: it tries a small library of visual rules, scores how well they fit the grid, predicts the missing cell, and ranks the answer options.

## Features

- Synthetic puzzle generator (no copyrighted datasets)
- Three rule families (easy to extend):
  - **COUNT**: object-count progression
  - **ROTATE**: rotate 90-deg stepwise across the row
  - **XOR**: boolean mask composition via XOR
- Explainable solver with per-rule scoring + human-readable trace
- CLI to generate a puzzle and solve it
- Simple evaluation script

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Generate a sample puzzle (writes images + puzzle.json)
python -m src.generator.make_puzzle --out examples/puzzle1 --seed 7 --family mixed

# Solve it (prints prediction + explanation)
python -m src.solver.solve_puzzle --puzzle examples/puzzle1/puzzle.json
```

## Project layout

```
vipr-smp/
  src/
    generator/        # puzzle generation
    solver/           # rule scoring + solving
    eval/             # benchmark script
  examples/           # sample puzzles
  tests/              # minimal unit tests
```

## License

MIT

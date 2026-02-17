from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np

from src.solver import utils
from src.utils.visualize_solution import visualize
from .utils import load_mask, mean_abs_diff, connected_components_count
from .rules_library import RULES

def _load_grid(puzzle_dir: Path, grid_files):
    grid = [[None]*3 for _ in range(3)]
    for r in range(3):
        for c in range(3):
            fname = grid_files[r][c]
            grid[r][c] = None if fname is None else load_mask(str(puzzle_dir/fname))
    return grid

def _load_options(puzzle_dir: Path, option_files):
    return [load_mask(str(puzzle_dir/f)) for f in option_files]

def _pick_by_expected_count(options, expected: int):
    counts = [connected_components_count(o) for o in options]
    idx = int(np.argmin([abs(c-expected) for c in counts]))
    return idx, counts

def solve(puzzle_path: Path):
    puzzle_dir = puzzle_path.parent
    puzzle = json.loads(puzzle_path.read_text(encoding="utf-8"))
    grid = _load_grid(puzzle_dir, puzzle["grid"])
    options = _load_options(puzzle_dir, puzzle["options"])

    results = []
    for rule in RULES:
        res = rule.score(grid)
        if res is not None:
            results.append(res)
    results.sort(key=lambda r: r.score)
    best = results[0] if results else None

    explanation = []
    if best is None:
        diffs = [float(np.mean(o)) for o in options]
        idx = int(np.argmin([abs(d - np.median(diffs)) for d in diffs]))
        explanation.append("No rule matched; used fallback ink-ratio heuristic.")
        return idx, {"best_rule": None, "scores": diffs}, "\n".join(explanation)

    explanation.append(f"Best rule: {best.name} (score={best.score:.4f}) based on {best.axis} {best.index}.")

    if best.name == "COUNT_PROGRESSION":
        c0 = connected_components_count(grid[2][0])
        c1 = connected_components_count(grid[2][1])
        expected = c1 + (c1 - c0)
        idx, counts = _pick_by_expected_count(options, expected)
        explanation.append(f"Expected component count: {expected} (from {c0}->{c1}).")
        explanation.append(f"Option counts: {counts}. Picked {idx}.")
        return idx, {"best_rule": best.__dict__, "expected": expected, "option_counts": counts}, "\n".join(explanation)

    rule_obj = next(r for r in RULES if r.name == best.name)
    pred = rule_obj.predict(grid, best)
    diffs = [mean_abs_diff(o, pred) for o in options]
    idx = int(np.argmin(diffs))
    explanation.append("Ranked options by mean-absolute-difference to predicted mask.")
    explanation.append(f"Option diffs: {[round(d,4) for d in diffs]}. Picked {idx}.")
    return idx, {"best_rule": best.__dict__, "option_diffs": diffs}, "\n".join(explanation)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--puzzle", required=True, help="Path to puzzle.json")
    args = ap.parse_args()

    idx, _, expl = solve(Path(args.puzzle))
    print(f"Predicted option index: {idx}")
    print("\n--- Explanation ---")
    print(expl)
    # visualize(args.puzzle, idx, out="solution.png")

if __name__ == "__main__":
    main()

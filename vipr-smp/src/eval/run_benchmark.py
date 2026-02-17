from __future__ import annotations
import argparse, json, random
from pathlib import Path
from src.generator.make_puzzle import FAMILIES, _save_grid, _save_options
from src.solver.solve_puzzle import solve

def generate_one(outdir: Path, seed: int, family: str):
    outdir.mkdir(parents=True, exist_ok=True)
    grid, answer, meta = FAMILIES[family](seed=seed)
    grid_files = _save_grid(outdir, grid)
    option_files, correct_idx = _save_options(outdir, answer, n_options=8, seed=seed)
    puzzle = {
        "seed": seed,
        "family": meta.get("family", family.upper()),
        "meta": meta,
        "grid": grid_files,
        "options": option_files,
        "correct_index": correct_idx,
        "notes": "Missing cell is grid[2][2].",
    }
    (outdir/"puzzle.json").write_text(json.dumps(puzzle, indent=2), encoding="utf-8")
    return outdir/"puzzle.json", correct_idx

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="examples/bench")
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--family", choices=["count","rotate","xor","mixed"], default="mixed")
    args = ap.parse_args()

    out = Path(args.out)
    rng = random.Random(args.seed)
    fams = ["count","rotate","xor"]

    correct = 0
    for i in range(args.n):
        fam = rng.choice(fams) if args.family == "mixed" else args.family
        pjson, truth = generate_one(out/f"p{i:03d}", seed=args.seed+i, family=fam)
        pred, _, _ = solve(pjson)
        correct += int(pred == truth)

    print(f"Accuracy: {correct}/{args.n} = {correct/args.n:.3f}")

if __name__ == "__main__":
    main()

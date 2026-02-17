from __future__ import annotations
import argparse, json, random
from pathlib import Path
from PIL import Image
from .rules import family_count_progression, family_rotate, family_xor

FAMILIES = {
    "count": family_count_progression,
    "rotate": family_rotate,
    "xor": family_xor,
}

def _save_grid(outdir: Path, grid_imgs):
    paths = []
    for r in range(3):
        row = []
        for c in range(3):
            cell = grid_imgs[r][c]
            if cell is None:
                row.append(None)
            else:
                fname = f"cell_{r}{c}.png"
                cell.save(outdir / fname)
                row.append(fname)
        paths.append(row)
    return paths

def _save_options(outdir: Path, answer_img, n_options: int = 8, seed: int = 0):
    rng = random.Random(seed + 999)
    correct_idx = rng.randint(0, n_options-1)
    option_files = []
    for i in range(n_options):
        fname = f"option_{i}.png"
        fpath = outdir / fname
        if i == correct_idx:
            answer_img.save(fpath)
        else:
            img = answer_img.copy()
            if rng.random() < 0.5:
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
            else:
                img = img.rotate(rng.choice([90,180,270]), resample=Image.NEAREST, fillcolor=255)
            img.save(fpath)
        option_files.append(fname)
    return option_files, correct_idx

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="Output directory (e.g., examples/puzzle1)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--family", choices=["count","rotate","xor","mixed"], default="mixed")
    args = ap.parse_args()

    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)

    fam_key = random.Random(args.seed).choice(list(FAMILIES.keys())) if args.family == "mixed" else args.family
    grid, answer, meta = FAMILIES[fam_key](seed=args.seed)

    grid_files = _save_grid(outdir, grid)
    option_files, correct_idx = _save_options(outdir, answer, n_options=8, seed=args.seed)

    puzzle = {
        "seed": args.seed,
        "family": meta.get("family", fam_key.upper()),
        "meta": meta,
        "grid": grid_files,
        "options": option_files,
        "correct_index": correct_idx,
        "notes": "Missing cell is grid[2][2].",
    }

    (outdir/"puzzle.json").write_text(json.dumps(puzzle, indent=2), encoding="utf-8")
    print(f"Wrote puzzle to: {outdir}")
    print(f"Family: {puzzle['family']} | Correct option index (for eval): {correct_idx}")

if __name__ == "__main__":
    main()

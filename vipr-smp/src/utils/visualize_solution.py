from pathlib import Path
from PIL import Image, ImageDraw
import json

CELL = 128
PAD = 12
BG = (245, 245, 245)

def load_gray(p):
    return Image.open(p).convert("L")

def visualize(puzzle_dir: str, predicted_idx: int, out="solution.png"):
    puzzle_dir = Path(puzzle_dir)
    puzzle = json.loads((puzzle_dir / "puzzle.json").read_text())

    grid = puzzle["grid"]
    options = puzzle["options"]

    # canvas size
    width = max(3 * CELL + 2 * PAD, 8 * CELL + 7 * PAD)
    height = 3 * CELL + 2 * PAD + CELL + 2 * PAD

    canvas = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(canvas)

    # draw grid
    for r in range(3):
        for c in range(3):
            x = c * (CELL + PAD)
            y = r * (CELL + PAD)
            fname = grid[r][c]
            if fname:
                img = load_gray(puzzle_dir / fname)
                canvas.paste(img, (x, y))
            else:
                draw.rectangle(
                    [x, y, x + CELL, y + CELL],
                    outline=(180, 180, 180),
                    width=3
                )

    # draw options
    y0 = 3 * CELL + 3 * PAD
    for i, fname in enumerate(options):
        x = i * (CELL + PAD)
        img = load_gray(puzzle_dir / fname)
        canvas.paste(img, (x, y0))

        if i == predicted_idx:
            draw.rectangle(
                [x, y0, x + CELL, y0 + CELL],
                outline=(0, 200, 0),
                width=6
            )

    canvas.save(puzzle_dir / out)
    print(f"Saved {out}")
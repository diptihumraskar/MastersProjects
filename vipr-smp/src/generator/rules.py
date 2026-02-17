from __future__ import annotations
import random
import numpy as np
from PIL import Image
from .primitives import blank, random_shape

def img_to_mask(img: Image.Image, threshold: int = 200) -> np.ndarray:
    arr = np.array(img.convert("L"))
    return arr < threshold

def mask_to_img(mask: np.ndarray) -> Image.Image:
    arr = np.where(mask, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="L")

def make_cell_with_n_shapes(n: int) -> Image.Image:
    img = blank()
    for _ in range(n):
        random_shape(img)
    return img

def family_count_progression(seed: int | None = None):
    """Across each row: object count increases by +d, d fixed for puzzle."""
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    d = random.choice([1, 2])
    base = random.choice([1, 2, 3])
    grid_counts = [
        [base, base+d, base+2*d],
        [base+1, base+1+d, base+1+2*d],
        [base+2, base+2+d, None],
    ]
    grid_imgs = [[None]*3 for _ in range(3)]
    for r in range(3):
        for c in range(3):
            if grid_counts[r][c] is None:
                continue
            grid_imgs[r][c] = make_cell_with_n_shapes(grid_counts[r][c])
    answer = make_cell_with_n_shapes(base+2+2*d)
    meta = {"family":"COUNT", "d": d, "base": base}
    return grid_imgs, answer, meta

def family_rotate(seed: int | None = None):
    """Across each row: rotate 90 degrees each step."""
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    def make_row():
        a = make_cell_with_n_shapes(random.choice([1,2,3]))
        am = img_to_mask(a)
        b = mask_to_img(np.rot90(am, k=1))
        c = mask_to_img(np.rot90(am, k=2))
        return a, b, c, am

    grid_imgs = [[None]*3 for _ in range(3)]
    row_masks = []
    for r in range(3):
        a,b,c,am = make_row()
        grid_imgs[r][0], grid_imgs[r][1], grid_imgs[r][2] = a,b,c
        row_masks.append(am)

    answer = mask_to_img(np.rot90(row_masks[2], k=2))
    grid_imgs[2][2] = None
    meta = {"family":"ROTATE", "k_step": 1}
    return grid_imgs, answer, meta

def family_xor(seed: int | None = None):
    """Across each row: C = A XOR B."""
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    def make_pair():
        a = make_cell_with_n_shapes(random.choice([1,2,3]))
        b = make_cell_with_n_shapes(random.choice([1,2,3]))
        am, bm = img_to_mask(a), img_to_mask(b)
        c = mask_to_img(np.logical_xor(am, bm))
        return a,b,c,am,bm

    grid_imgs = [[None]*3 for _ in range(3)]
    row_ab = []
    for r in range(3):
        a,b,c,am,bm = make_pair()
        grid_imgs[r][0], grid_imgs[r][1], grid_imgs[r][2] = a,b,c
        row_ab.append((am,bm))

    am,bm = row_ab[2]
    answer = mask_to_img(np.logical_xor(am,bm))
    grid_imgs[2][2] = None
    meta = {"family":"XOR"}
    return grid_imgs, answer, meta

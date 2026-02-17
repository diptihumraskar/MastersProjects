from __future__ import annotations
import numpy as np
from PIL import Image

def load_mask(path: str, threshold: int = 200) -> np.ndarray:
    """Load image and return a boolean mask where True means 'ink'."""
    img = Image.open(path).convert("L")
    arr = np.array(img)
    return arr < threshold

def save_mask(mask: np.ndarray, path: str) -> None:
    """Save boolean mask as PNG (black ink on white background)."""
    img = Image.fromarray(np.where(mask, 0, 255).astype(np.uint8), mode="L")
    img.save(path)

def mean_abs_diff(a: np.ndarray, b: np.ndarray) -> float:
    a = a.astype(np.float32)
    b = b.astype(np.float32)
    return float(np.mean(np.abs(a - b)))

def rotate90(mask: np.ndarray, k: int = 1) -> np.ndarray:
    return np.rot90(mask, k=k)

def xor(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    return np.logical_xor(a, b)

def connected_components_count(mask: np.ndarray) -> int:
    """Count 4-connected components in a boolean mask."""
    h, w = mask.shape
    visited = np.zeros_like(mask, dtype=bool)

    def neighbors(y, x):
        if y > 0: yield y-1, x
        if y+1 < h: yield y+1, x
        if x > 0: yield y, x-1
        if x+1 < w: yield y, x+1

    count = 0
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not visited[y, x]:
                count += 1
                stack = [(y, x)]
                visited[y, x] = True
                while stack:
                    cy, cx = stack.pop()
                    for ny, nx in neighbors(cy, cx):
                        if mask[ny, nx] and not visited[ny, nx]:
                            visited[ny, nx] = True
                            stack.append((ny, nx))
    return count

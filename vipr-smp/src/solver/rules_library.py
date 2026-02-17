from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Dict, Any, List
import numpy as np
from .utils import mean_abs_diff, connected_components_count, rotate90, xor

Grid = List[List[np.ndarray]]  # 3x3 boolean masks, with None for missing cell

@dataclass
class RuleResult:
    name: str
    score: float
    axis: str   # "row" or "col"
    index: int  # which row/col matched best
    details: Dict[str, Any]

class Rule:
    name: str
    def score(self, grid: Grid) -> Optional[RuleResult]:
        raise NotImplementedError
    def predict(self, grid: Grid, result: RuleResult) -> np.ndarray:
        raise NotImplementedError

class XorRule(Rule):
    name = "XOR_COMPOSITION"
    def score(self, grid: Grid) -> Optional[RuleResult]:
        best = None
        for r in range(3):
            a,b,c = grid[r]
            if a is None or b is None or c is None:
                continue
            s = mean_abs_diff(c, xor(a,b))
            if best is None or s < best.score:
                best = RuleResult(self.name, float(s), "row", r, {})
        for c in range(3):
            a = grid[0][c]; b = grid[1][c]; d = grid[2][c]
            if a is None or b is None or d is None:
                continue
            s = mean_abs_diff(d, xor(a,b))
            if best is None or s < best.score:
                best = RuleResult(self.name, float(s), "col", c, {})
        return best

    def predict(self, grid: Grid, result: RuleResult) -> np.ndarray:
        return xor(grid[2][0], grid[2][1]) if result.axis == "row" else xor(grid[0][2], grid[1][2])

class Rotate90Rule(Rule):
    name = "ROTATE_90_STEP"
    def score(self, grid: Grid) -> Optional[RuleResult]:
        best = None
        for r in range(3):
            if grid[r][2] is None:
                continue
            a,b,c = grid[r]
            s = mean_abs_diff(b, rotate90(a,1)) + mean_abs_diff(c, rotate90(b,1))
            if best is None or s < best.score:
                best = RuleResult(self.name, float(s), "row", r, {"k": 1})
        for c in range(3):
            if grid[2][c] is None:
                continue
            a = grid[0][c]; b = grid[1][c]; d = grid[2][c]
            s = mean_abs_diff(b, rotate90(a,1)) + mean_abs_diff(d, rotate90(b,1))
            if best is None or s < best.score:
                best = RuleResult(self.name, float(s), "col", c, {"k": 1})
        return best

    def predict(self, grid: Grid, result: RuleResult) -> np.ndarray:
        # For our generator, missing is [2][2] and row3 follows a -> rot90(a) -> rot180(a)
        if result.axis == "row":
            return rotate90(grid[2][0], 2)
        return rotate90(grid[0][2], 2)

class CountProgressionRule(Rule):
    name = "COUNT_PROGRESSION"
    def score(self, grid: Grid) -> Optional[RuleResult]:
        best = None

        def prog_error(vals):
            a,b,c = vals
            return abs((b-a) - (c-b))

        for r in range(3):
            if grid[r][2] is None:
                continue
            vals = [connected_components_count(grid[r][c]) for c in range(3)]
            s = prog_error(vals)
            if best is None or s < best.score:
                best = RuleResult(self.name, float(s), "row", r, {"counts": vals})
        for c in range(3):
            if grid[2][c] is None:
                continue
            vals = [connected_components_count(grid[r][c]) for r in range(3)]
            s = prog_error(vals)
            if best is None or s < best.score:
                best = RuleResult(self.name, float(s), "col", c, {"counts": vals})
        return best

    def predict(self, grid: Grid, result: RuleResult) -> np.ndarray:
        raise RuntimeError("COUNT rule predicts an expected component count, not a mask.")

RULES = [XorRule(), Rotate90Rule(), CountProgressionRule()]

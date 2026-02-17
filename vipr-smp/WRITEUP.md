# Project Write-up: ViPR-SMP (Visual Pattern Reasoning for Synthetic Matrix Puzzles)

## Motivation
Visual matrix puzzles evaluate an agent’s ability to infer a transformation rule from a grid of images and apply it to predict a missing cell.  
This project demonstrates that capability using a **fully synthetic** dataset (seed-controlled), making it safe to publish and easy to benchmark.

## Problem
Input:
- 3×3 grid with bottom-right missing
- 8 candidate options

Output:
- index of the best option + explanation

## Dataset (Synthetic generator)
The generator creates puzzles from rule families:
- **COUNT**: object count forms an arithmetic progression
- **ROTATE**: 90-degree rotation step across the row
- **XOR**: boolean composition (C = A XOR B)

Each puzzle is reproducible from a seed and saved as PNGs + `puzzle.json`.

## Method
1. Convert each image to a binary mask (ink vs background).
2. Score candidate rules by how consistently they explain complete rows/cols.
3. Use the best rule to predict the missing cell (mask prediction for XOR/ROTATE; expected-count for COUNT).
4. Rank options and output an explanation trace.

## Evaluation
Run:
```bash
python -m src.eval.run_benchmark --n 100 --family mixed
```

## Limitations / future work
- Add more families (reflect, translate, union/intersection, size changes).
- Improve perception features (moments, symmetry, orientation).
- Add a small learned ranker to resolve ambiguous cases.

## Interview pitch (30 sec)
“I built an explainable visual reasoning agent for synthetic 3×3 matrix puzzles. I generate puzzles from seeded rule families, binarize images into masks, score transformation rules across rows/columns, and choose the option that best matches the predicted missing cell. It’s reproducible, publishable, and designed for error analysis and extension.”

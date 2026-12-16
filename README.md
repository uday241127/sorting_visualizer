# Sorting Visualiser

An animated **bubble sort** visualiser built with Python and Pygame. Enter how many bars you want, and watch the algorithm sort a random array one comparison at a time.

## Features

- Random array of any size you choose, with bar heights between 1 and 399
- Step-by-step bubble sort, written as a function that does **one comparison per call**, so the animation never blocks
- Colour coding:
  - **Red**: elements not yet sorted
  - **Green**: the two elements being compared
  - **Blue**: elements already in their final position
- Press **R** at any time during a sort to generate a new random array and restart

## How it works

- `random_gen()` creates the array with NumPy.
- `step(arr)` performs a single comparison (and swap if needed) and moves the `i` and `j` pointers. It returns the compared pair so the drawing code can highlight it.
- The main loop runs at 60 FPS and calls `step()` every 3 frames (`step_inc = 3`).
- `draw_bars()` redraws all the bars each frame. The last `k` bars are drawn in blue, since each pass of bubble sort fixes one more element at the end.

## Requirements

- Python 3.8 or newer
- `pygame`
- `numpy`

```bash
pip install pygame numpy
```

## Run

```bash
python main.py
```

Type the number of elements in the terminal when prompted (for example, `50`). A 900 × 500 window opens and the sort starts straight away.

## Controls

| Key | Action |
|-----|--------|
| `R` | New random array and restart |
| Close window | Quit |

When the array is fully sorted, the final state stays on screen for 2 seconds and the window closes.

## Possible improvements

- Add other algorithms (selection, insertion, merge, quick sort) with a menu to choose between them
- Add a key to change the animation speed
- Show the number of comparisons and swaps

## Project structure

```
sorting_visualizer/
└── main.py
```

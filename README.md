# Routine Builder

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Build step-by-step morning, night, or study routines — then run them like a checklist.

## Features

- Create a named routine from a comma-separated step list
- Run a routine step by step with a completion count
- Tracks how many times each routine has been completed
- Routines saved to `routines.json`

## How to Run

```bash
python3 routine_builder.py --demo
python3 routine_builder.py create "Morning" "Wake up,Brush teeth,Exercise,Breakfast"
python3 routine_builder.py list
python3 routine_builder.py run Morning --auto
python3 routine_builder.py
```

## Example output

```
Your Routines
---------------------------------------------
Morning — 6 steps, completed 0 time(s)
  1. Wake up at 6:30
  2. Drink water
  3. Brush teeth
  4. Exercise 20 min
  5. Breakfast
  6. Review today's plan

Running routine: Morning
  [1/6] Wake up at 6:30 — done
  ...
Routine finished: 6/6 steps done. Total completions: 1
```

## Author

Author: Shabd Vyas

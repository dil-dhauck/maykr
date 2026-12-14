---
name: check-maykr
description: Run a quick health check of maykr - generates one workbook per environment in a temp folder and reports missing variables, missing synonyms, missing fields or crashes. Use after any change to body.py, header.py, columns.py, synonyms.py, filler.py or an environment file, or when the user asks "does it still work?".
---

# Check maykr

Run from the project root:

```bash
python .claude/skills/check-maykr/check.py
```

The script never touches the real `~/.config/maykr/config.json` or the real output folder. It sets a temporary HOME with its own config and deletes everything afterwards.

## What it checks

1. Every `self.variables.X` used in `generator/body.py` exists in **every** `environments/variables_*.py` file. (Most common bug: a new list added to deqa21 only.)
2. Every `synonyms.X` used in `generator/header.py` exists in `assets/synonyms.py`.
3. For every environment in `main.py` `VARIABLES`: runs `Filler.create_all_data()`, checks that every field in the column map is in the records, checks no value is a list/dict (the `pick_random([LIST, " "])` mistake), writes the workbook and prints one line per entity (sheet name, row count, first header).

Ends with `All good.` or a numbered list of problems (exit code 1).

## How to use the result

- Fix the problems it lists, then run it again until it says `All good.`
- A `KeyError` while creating data usually means a field is in `columns.py` but missing from `header.py` (the header dict must contain every field that has a column).
- If dependencies are missing: `pip install -e .` from the project root.
- Report the short summary to the user, not the whole output.

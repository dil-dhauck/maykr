---
name: add-field
description: Add a new column/field to an existing maykr entity (company, address, individual, appointment, corporate relationship). Use when the user wants a new column in a generated sheet, e.g. "add industrial classification to companies".
---

# Add a field to an existing entity

A field lives in 5 places (plus 1 if it uses environment values). Use the **same field name** (snake_case) everywhere.

## Steps

1. **`src/maykr/generator/columns.py`** - add `"<COL>": "<field_name>"` to the entity's `*_COLUMNS` dict.
   - Pick the next free column letter, keep the dict in column order.
   - Add `# mandatory` comment if the import requires it.
   - Do not reuse a letter that is already taken (Company Data currently leaves T and U empty - ask before filling them).

2. **`src/maykr/generator/body.py`** - add `"<field_name>": <value>` to the entity's method.
   - Mandatory value: just the value.
   - Optional value: `self.utils.pick_random([<value>, " "])` - a single space means "empty".
   - Optional value from an env list: `self.utils.pick_random([self.utils.pick_random(self.variables.LIST), " "])` - never `pick_random([self.variables.LIST, " "])`, that returns the whole list.
   - Dates: `self.utils.random_date()` / `random_date(is_mandatory=True)`. Booleans: `self.utils.random_bool()`.

3. **`src/maykr/generator/header.py`** - add `"<field_name>": (self.utils.pick_header(synonyms.<FIELD>_HEADERS)),` in the same method.

4. **`src/maykr/assets/synonyms.py`** - add `<FIELD>_HEADERS = [...]` with the "real" header first and a handful of realistic alternatives (that is what makes the files hard for the AI to map). Reuse an existing list if one fits (e.g. `TRACKING_NOTES_HEADERS`).

5. **`src/maykr/generator/record_types.py`** - add `<field_name>: <type>` to the entity's TypedDict (`Company`, `Individual`, ...), same position and comment as in body.py.
   - Most values are `str`. If the value can be something else *or* `" "`, use `Union[<type>, str]` (e.g. `Union[date, str]`).

6. **Only if the value comes from the environment**: add the list to **every** file in `src/maykr/environments/` (deqa21, derg11, aws_qa, aws_regression). If the user only gave values for one env, ask for the others or copy them and say so.

7. Run the `check-maykr` skill and fix whatever it reports (it also compares body.py with record_types.py). Optionally `cd src && mypy maykr --ignore-missing-imports`.

## Style

Keep it plain - one line per field, same layout as the surrounding lines. No new helpers, classes or abstractions. If a helper is really needed, it goes in `utils.py`.

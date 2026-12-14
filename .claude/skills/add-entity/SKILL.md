---
name: add-entity
description: Add a whole new entity / sheet type to maykr (like appointments or corporate relationships), including linking it to companies or individuals that were already generated. Use when the user wants a new kind of record or a new sheet in the test files.
---

# Add a new entity

Look at `add_corporate_relationships` / `add_appointments` in `filler.py` and copy that shape. The flow is:

`fill_all_sheets()` -> `create_all_data()` (build records into `self.data`) -> `write_all_data()` (write every entity, creates missing sheets).

Before starting, ask the user (if not already clear): the sheet name, the list of fields and which are mandatory, and what the entity links to (company? individual? both?) and how many rows.

## Steps

1. **`generator/columns.py`** - add `<ENTITY>_COLUMNS: Dict[str, str] = {"A": "...", ...}`. Put link fields (e.g. `company_id`) first, mark mandatory ones with a comment.

2. **`generator/body.py`** - add `def <entity>(self, <linked records>) -> Dict:` returning one plain dict with every field.
   - Linked values come from the passed records: `company["company_id"]`, `individual["entity_reference"]`.
   - Optional values: `self.utils.pick_random([<value>, " "])`.

3. **`generator/header.py`** - add `def <entity>(self) -> Dict:` with `"<field>": (self.utils.pick_header(synonyms.X_HEADERS))` for every field.

4. **`assets/synonyms.py`** - add any missing `*_HEADERS` lists.

5. **`environments/variables_*.py`** - add any new value lists to **all four** environment files.

6. **`config.py`** - if the row count should be configurable, add `self.number_of_<entities> = self.config.get("number_of_<entities>", self.ENTITIES_COUNT)`.

7. **`filler.py`**
   - import the new `*_COLUMNS`
   - add `add_<entities>()`: get what it needs with `self.utils.get_records(self.data, "companies")`, build `records` in a simple for loop, then `self.utils.save(self.data, name=..., sheet=..., columns=..., headers=self.header.<entity>(), records=records)`
   - call it in `create_all_data()` **after** everything it uses (dependent entities go in the second block)

8. Sheet: `write_all_data` creates the sheet if it is not in `assets/template.xlsx`, so you don't need to edit the template.

9. Run the `check-maykr` skill and fix whatever it reports.

## Style

The user wants plain, readable step functions - no dataclasses, no lambdas, no generic "entity registry". One `add_x` method per entity, same shape as the existing ones. Shared helpers go in `utils.py` and take `data` / `workbook` as arguments.

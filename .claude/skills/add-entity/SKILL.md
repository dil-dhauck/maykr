---
name: add-entity
description: Add a whole new entity / sheet type to maykr (like appointments or corporate relationships), including linking it to companies or individuals that were already generated. Use when the user wants a new kind of record or a new sheet in the test files.
---

# Add a new entity

Look at `add_corporate_relationships` / `add_appointments` in `filler.py` and copy that shape. The flow is:

`maykr <env> --<entity>` -> `fill_all_sheets(entities)` -> `create_all_data(entities)` (adds dependencies, builds records into `self.data`) -> `write_all_data()` (write every entity, create missing sheets, remove unused template sheets).

Before starting, ask the user (if not already clear): the sheet name, the list of fields and which are mandatory, and what the entity links to (company? individual? both?) and how many rows.

## Steps

1. **`generator/columns.py`** - add `<ENTITY>_COLUMNS: Columns = {"A": "...", ...}`. Put link fields (e.g. `company_id`) first, mark mandatory ones with a comment.

2. **`generator/record_types.py`** - add `class <Entity>(TypedDict):` with every field and its type (`str`, or `Union[date, str]` etc. when it can be `" "`), add it to `Record = Union[...]`. Also add it to `RECORD_TYPES` in `.claude/skills/check-maykr/check.py`.

3. **`generator/body.py`** - add `def <entity>(self, <linked records>) -> <Entity>:` returning one plain dict with every field. Type the linked records too, e.g. `(self, individual: Individual, company: Company)`.
   - Linked values come from the passed records: `company["company_id"]`, `individual["entity_reference"]`.
   - Optional values: `self.utils.pick_random([<value>, " "])`.

4. **`generator/header.py`** - add `def <entity>(self) -> Headers:` with `"<field>": (self.utils.pick_header(synonyms.X_HEADERS))` for every field.

5. **`assets/synonyms.py`** - add any missing `*_HEADERS` lists.

6. **`environments/variables_*.py`** - add any new value lists to **all four** environment files.

7. **`config.py`** - add `self.number_of_<entities>: int = self.ENTITIES_COUNT` (all settings live in config.py, nothing is read from ~/.config).

8. **`filler.py`**
   - import the new `*_COLUMNS` and the new type from `record_types`
   - add the name to `ALL_ENTITIES` (in creation order)
   - if it needs other entities, add it to `DEPENDENCIES`, e.g. `"<entities>": ["companies", "individuals"]`
   - add `add_<entities>()`: get what it needs with `companies: List[Company] = self.utils.get_records(self.data, "companies")`, build `records: List[<Entity>] = []` in a simple for loop, then `self.utils.save(self.data, name=..., sheet=..., columns=..., headers=self.header.<entity>(), records=records)`
   - call it in `create_all_data()` inside `if "<entities>" in needed:`, **after** everything it uses (dependent entities go in the second block)

9. **Can other entities depend on this one?** Then also add `<ENTITY>_MANDATORY_COLUMNS` in `columns.py` (only mandatory fields + the link field, letters from A), give `add_<entities>(self, only_mandatory: bool = False)` the same column switch as `add_companies`, and call it with `only_mandatory="<entities>" not in entities`.

10. **`main.py`** - add a `--<entity>` flag to `create()` (the only command, run as `maykr <env>`) (`typer.Option(False, "--<entity>", help="<Sheet name> sheet")`) and `if <entity>: entities.append("<entities>")`. Update the README usage too.

11. Sheet: `write_all_data` creates the sheet if it is not in `assets/template.xlsx` and removes unused template sheets, so you don't need to edit the template.

12. Run the `check-maykr` skill and fix whatever it reports (it also runs every entity on its own, like `--<entity>`).

## Style

The user wants plain, readable step functions - no dataclasses, no lambdas, no generic "entity registry". One `add_x` method per entity, same shape as the existing ones. Shared helpers go in `utils.py` and take `data` / `workbook` as arguments.

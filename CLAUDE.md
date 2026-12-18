# maykr

CLI that generates randomized test Excel import files for the Quake team's AI assistant (Data Import QA). Headers are randomized from synonym lists so the AI has to map them; values come from Faker plus per-environment lists.

Run: `maykr <env> [--company] [--address] [--individual] [--appointment] [--corporate-relationship] [--share-class]` (envs in `main.py` `Env`: derg011, deqa021, awsreg, awsqa). No flag = every sheet.
Config: only `src/maykr/config.py` (`output_directory`, `number_of_files_to_generate`, `number_of_companies`, `number_of_addresses`, `number_of_individuals`, `number_of_corporate_relationships`). Nothing is read from `~/.config`. Files go to `<output_directory>/maykr/<env>_<random>.xlsx`.

## How it fits together

```
main.py            typer CLI with a single command (no @app.callback, no second command,
                   otherwise `maykr <env>` stops working), picks the environment module,
                   turns --<entity> flags into a list like ["appointments"]
make_file.py       loops number_of_files, loads assets/template.xlsx, calls Filler, saves
filler.py          ALL_ENTITIES, DEPENDENCIES
                   fill_all_sheets(entities) -> create_all_data(entities) -> write_all_data()
                   one add_<entity>() per entity, each saved in self.data under a name
generator/record_types.py  TypedDicts Company, Address, Individual, Appointment,
                       CorporateRelationship, ShareClass (+ Columns, Headers, Record, EntityData, Data)
generator/body.py      one method per entity -> plain dict typed as e.g. Company
generator/header.py    one method per entity -> {field: random header from synonyms}
generator/columns.py   *_COLUMNS: {"A": field, ...} per entity,
                       *_MANDATORY_COLUMNS for entities other entities depend on
assets/synonyms.py     *_HEADERS lists (header alternatives)
environments/variables_*.py   value lists per environment (COUNTRIES, POSITIONS, ...)
utils.py           helpers: pick_random, number, random_date, random_bool,
                   save, get_records, get_or_create_sheet, write_records,
                   add_dependencies, remove_unused_sheets
```

Entities and sheets: companies -> "Company Data", addresses -> "New Addresses", individuals -> "Individuals", appointments -> "Appointments" (company + random individual), corporate_relationships -> "Corporate Relationships" (two different companies), share_classes -> "Share Classes" (one per company, the issuing company). Sheets not in the template are created at write time; template sheets that got no data are removed.

Selecting entities: only the chosen entities are created. Their dependencies (`DEPENDENCIES` in filler.py: appointments -> companies + individuals, corporate_relationships -> companies, share_classes -> companies) are added automatically with only their `*_MANDATORY_COLUMNS` (link field like `company_id` / `entity_reference` included). If the user also chose the dependency itself, it gets all columns.

Dependent entities read earlier ones with `self.utils.get_records(self.data, "companies")`, so order in `create_all_data()` matters.

## Conventions

- A field name is the same in columns.py, body.py, header.py and record_types.py. Every field in a column map must exist in both body and header dicts, and every body field must be in the entity's TypedDict.
- Use the named types, not bare `Dict`/`List[Dict]`: `-> Company`, `individual: Individual`, `companies: List[Company] = self.utils.get_records(...)`, `columns: Columns`, `-> Headers`, `data: Data`. Records stay plain dicts at runtime.
- Fields that can be `" "` or another type are `Union[<type>, str]` in record_types.py.
- Type check: `cd src && mypy maykr --ignore-missing-imports` (should say no issues).
- Optional/empty value is a single space `" "`: `self.utils.pick_random([value, " "])`.
- Optional env value: `pick_random([pick_random(self.variables.LIST), " "])` - never `pick_random([self.variables.LIST, " "])`.
- Any list used from `self.variables` must exist in **all** environment files.
- `entity_reference` / `entity_id` being `" "` sometimes is intentional, don't flag it.

## Style (important)

- Keep code plain and readable: simple step functions and for loops, same shape as the existing `add_*` methods.
- No dataclasses, lambdas, registries or clever abstractions.
- Shared helpers go in `utils.py` and take `data` / `workbook` as arguments.
- When showing code, give complete blocks, not `...` placeholders.

## Before finishing a change

Run `python .claude/skills/check-maykr/check.py` and make sure it says `All good.`
Skills in `.claude/skills/`: check-maykr, add-field, add-entity, add-environment.

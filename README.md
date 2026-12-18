# Maykr

Generate realistic test Excel files for development and testing the AI assistant made by Quake team.


## Installation

Install the required dependency:

```bash
pip install typer
pip install openpyxl
pip install faker
pip install wordhoard
```

Than simply install maykr:
```bash
git clone https://github.com/dil-dhauck/maykr.git
cd maykr && pip install -e .
```

## Configuration

All settings are in `src/maykr/config.py`, edit the values there:

```python
ENTITIES_COUNT: int = 2                                # rows per sheet
OUTPUT_DIRECTORY: str = "~/Documents/test_files/"      # where files are saved
...
self.number_of_files_to_generate: int = 5
self.number_of_companies: int = self.ENTITIES_COUNT  # rows per sheet
...
```

`output_directory` is where generated files will be saved. No config file outside the project is needed.

## Usage

Generate test files:

for deqa21 (every sheet):
```bash
maykr deqa021
```

Only the sheets you want, with one or more `--<entity>` flags:
```bash
maykr deqa021 --company
maykr deqa021 --individual --address
maykr deqa021 --appointment
```

Available flags: `--company`, `--address`, `--individual`, `--appointment`, `--corporate-relationship`, `--share-class`.

Some entities need others to exist. These are added automatically, with only their mandatory columns:

- `--appointment` also makes Company Data and Individuals
- `--corporate-relationship` also makes Company Data
- `--share-class` also makes Company Data

If you also pass the flag of the dependency (e.g. `--appointment --company`), that sheet gets all its columns.

The files are created in `<output_directory>/maykr/` and named after the environment, e.g.:

```text
~/Documents/test_files/maykr/deqa021_48213977.xlsx
```

for more QA info about Data Import, check out our confluence page:

[Confluence Page](https://diligentbrands.atlassian.net/wiki/spaces/BPOW/folder/7412810128?atlOrigin=eyJpIjoiMzc1Zjc0OTEwZTYwNDIyZTk5Mjg0OWQxZmM1ZTdkZWEiLCJwIjoiYyJ9)

"""
Quick health check for maykr.

Run from the project root:
    python .claude/skills/check-maykr/check.py

What it does:
1. static check: every self.variables.X used in body.py exists in every environment file
2. static check: every synonyms.X used in header.py exists in assets/synonyms.py
3. for every environment: build all data, check every column field is in the records,
   write one workbook into a temp folder and print a short summary per sheet

It uses a temporary HOME with its own config.json, so your real
~/.config/maykr/config.json and output folder are never touched.
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "src" / "maykr"

problems = []


def static_checks() -> None:
    body = (SRC / "generator" / "body.py").read_text()
    header = (SRC / "generator" / "header.py").read_text()
    synonyms = (SRC / "assets" / "synonyms.py").read_text()

    # ignore commented-out lines
    body = "\n".join(line for line in body.splitlines() if not line.strip().startswith("#"))
    header = "\n".join(line for line in header.splitlines() if not line.strip().startswith("#"))

    used_variables = sorted(set(re.findall(r"self\.variables\.([A-Z_0-9]+)", body)))
    used_synonyms = sorted(set(re.findall(r"synonyms\.([A-Z_0-9]+)", header)))

    defined_synonyms = set(re.findall(r"^([A-Z_0-9]+)\s*=", synonyms, re.M))
    for name in used_synonyms:
        if name not in defined_synonyms:
            problems.append(f"header.py uses synonyms.{name}, but it is not in synonyms.py")

    for env_file in sorted((SRC / "environments").glob("variables_*.py")):
        defined = set(re.findall(r"^([A-Z_0-9]+)\s*=", env_file.read_text(), re.M))
        for name in used_variables:
            if name not in defined:
                problems.append(f"body.py uses variables.{name}, but it is missing in {env_file.name}")


def run_all_environments(tmp: Path) -> None:
    from openpyxl import load_workbook

    from maykr.filler import Filler
    from maykr.generator import record_types
    from maykr.main import VARIABLES

    RECORD_TYPES = {
        "companies": record_types.Company,
        "addresses": record_types.Address,
        "individuals": record_types.Individual,
        "appointments": record_types.Appointment,
        "corporate_relationships": record_types.CorporateRelationship,
    }
    checked_types = set()

    for env, module in VARIABLES.items():
        print(f"\n=== {env.name} ({module.__name__.split('.')[-1]}) ===")
        try:
            filler = Filler(module)
            filler.create_all_data()
        except Exception as error:
            problems.append(f"{env.name}: create_all_data failed: {type(error).__name__}: {error}")
            print("  FAILED while creating data:", error)
            continue

        for name, entity in filler.data.items():
            for record in entity["records"]:
                missing = [field for field in entity["columns"].values() if field not in record]
                if missing:
                    problems.append(f"{env.name}: '{name}' records are missing fields {missing}")
                    break
                lists = [field for field, value in record.items() if isinstance(value, (list, dict))]
                if lists:
                    problems.append(f"{env.name}: '{name}' has list/dict values in {lists} (pick_random on a list?)")
                    break

            # body.py and record_types.py must have the same fields
            record_type = RECORD_TYPES.get(name)
            if record_type is None:
                problems.append(f"'{name}' has no TypedDict in record_types.py (add it to RECORD_TYPES in check.py too)")
            elif entity["records"] and name not in checked_types:
                checked_types.add(name)
                in_body = set(entity["records"][0])
                in_type = set(record_type.__annotations__)
                if in_body - in_type:
                    problems.append(f"record_types.{record_type.__name__} is missing {sorted(in_body - in_type)}")
                if in_type - in_body:
                    problems.append(f"body.py '{name}' is missing {sorted(in_type - in_body)} from record_types.{record_type.__name__}")

        try:
            filler.write_all_data()
            path = tmp / f"check_{env.name}.xlsx"
            filler.workbook.save(path)
        except Exception as error:
            problems.append(f"{env.name}: writing failed: {type(error).__name__}: {error}")
            print("  FAILED while writing:", error)
            continue

        workbook = load_workbook(path)
        for name, entity in filler.data.items():
            ws = workbook[entity["sheet"]]
            first_col = next(iter(entity["columns"]))
            print(f"  {name:<25} sheet='{entity['sheet']}'  rows={len(entity['records'])}  "
                  f"{first_col}1='{ws[f'{first_col}1'].value}'")


def run_single_entities() -> None:
    """Like 'maykr create deqa021 --<entity>': only that sheet + its dependencies (mandatory columns)."""
    from maykr.environments import variables_deqa21
    from maykr.filler import ALL_ENTITIES, DEPENDENCIES, Filler

    print("\n=== one entity at a time (deqa21) ===")
    for entity in ALL_ENTITIES:
        try:
            filler = Filler(variables_deqa21)
            filler.fill_all_sheets([entity])
        except Exception as error:
            problems.append(f"--{entity}: failed: {type(error).__name__}: {error}")
            print(f"  {entity:<25} FAILED: {error}")
            continue

        expected = sorted([entity] + DEPENDENCIES.get(entity, []))
        if sorted(filler.data) != expected:
            problems.append(f"--{entity}: created {sorted(filler.data)}, expected {expected}")

        expected_sheets = sorted(e["sheet"] for e in filler.data.values())
        if sorted(filler.workbook.sheetnames) != expected_sheets:
            problems.append(f"--{entity}: workbook has sheets {filler.workbook.sheetnames}, expected {expected_sheets}")

        sheets = ", ".join(f"{e['sheet']} ({len(e['columns'])} cols)" for e in filler.data.values())
        print(f"  {entity:<25} -> {sheets}")


def main() -> None:
    static_checks()

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        config_dir = tmp / ".config" / "maykr"
        config_dir.mkdir(parents=True)
        (config_dir / "config.json").write_text(json.dumps({
            "output_directory": str(tmp / "out"),
            "number_of_files_to_generate": 1,
        }))
        os.environ["HOME"] = str(tmp)
        sys.path.insert(0, str(ROOT / "src"))

        run_all_environments(tmp)
        run_single_entities()

    print()
    if problems:
        print(f"{len(problems)} problem(s):")
        for problem in problems:
            print("  -", problem)
        sys.exit(1)
    print("All good.")


if __name__ == "__main__":
    main()

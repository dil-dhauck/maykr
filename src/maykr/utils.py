from datetime import datetime, timedelta
import random
from typing import Any, Dict, List, Mapping, Optional, Sequence

from faker import Faker
from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet

from maykr.config import Config
from maykr.generator.record_types import Columns, Data, Headers, Record

class Utils():

    def __init__(self):
        self.fake = Faker()
        self.config = Config()
        self._last_number = datetime.min

    def pick_random(self, items: list) -> str:
        return random.choice(items)

    def pick_header(self, items: list) -> str:
        return random.choice(items)

    def number(self) -> str:
        now = datetime.now()
        if now <= self._last_number:
            now = self._last_number + timedelta(microseconds=1)
        self._last_number = now
        return now.strftime("%M%S%f")

    def random_bool(self, is_mandatory: Optional[bool] = False) -> str:
        if is_mandatory:
            return self.pick_random(["Yes", "True", "No", "False"])
        else:
            return self.pick_random(["Yes", "True", "No", "False", " "])

    def random_date(self, is_mandatory: Optional[bool] = False) -> str:
        if is_mandatory:
            return str(self.fake.date_between(start_date="-10y", end_date="today"))
        else:
            return self.pick_random([str(self.fake.date_between(start_date="-10y", end_date="today")), " "])

    def new_file_name(self, env_name: str) -> str:
        """e.g. deqa021_48213977.xlsx"""
        return (
            f"{env_name}_{self.fake.unique.random_int(min=10000000, max=99999999)}.xlsx"
        )

    def write_records(self, ws: Worksheet, columns: Columns, headers: Dict[str, str], records: Sequence[Mapping[str, Any]]) -> None:
        """
        headers here are Excel column -> header text, e.g. {"A": "Entity ID"}
        records are any of the record types (Company, Individual, ...), seen as plain dicts
        because the field name comes from a variable here
        """
        for col, header in headers.items():
            ws[f"{col}1"] = header
        for row, record in enumerate(records, start=2):
            for col, field in columns.items():
                ws[f"{col}{row}"] = record[field]

    def get_or_create_sheet(self, workbook: Workbook, sheet_name: str) -> Worksheet:
        if sheet_name not in workbook.sheetnames:
            workbook.create_sheet(sheet_name)
        return workbook[sheet_name]

    def save(self, data: Data, name: str, sheet: str, columns: Columns, headers: Headers, records: Sequence[Record]) -> None:
        """Keep an entity's records in data so they can be written and reused by later entities."""
        sheet_headers: Dict[str, str] = {}
        for column, field in columns.items():
            sheet_headers[column] = headers[field]

        data[name] = {
            "sheet": sheet,
            "columns": columns,
            "headers": sheet_headers,
            "records": records,
        }

    def get_records(self, data: Data, name: str) -> List[Any]:
        """
        Get the records of an entity that was already created.
        Say what you get back where you call it, e.g.
            companies: List[Company] = self.utils.get_records(self.data, "companies")
        """
        if name not in data:
            raise ValueError(f"'{name}' was not created yet, check the order in create_all_data()")
        return list(data[name]["records"])

    def add_dependencies(self, entities: List[str], dependencies: Dict[str, List[str]]) -> List[str]:
        """Return the chosen entities plus every entity they need, e.g. appointments -> companies, individuals."""
        needed = list(entities)
        for entity in entities:
            for dependency in dependencies.get(entity, []):
                if dependency not in needed:
                    needed.append(dependency)
        return needed

    def remove_unused_sheets(self, workbook: Workbook, used_sheets: List[str]) -> None:
        """Delete every sheet (e.g. from the template) that got no data."""
        for sheet_name in list(workbook.sheetnames):
            if sheet_name not in used_sheets:
                workbook.remove(workbook[sheet_name])

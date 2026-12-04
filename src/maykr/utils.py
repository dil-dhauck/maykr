from datetime import datetime, timedelta
import random
from typing import Dict, List, Optional

from faker import Faker

from maykr.config import Config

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

    def new_file_name(self) -> str:
        return (
            f"test_file_{self.fake.unique.random_int(min=10000000, max=99999999)}.xlsx"
        )

    def write_records(self, ws, columns: Dict, headers: Dict, records: list) -> None:
        for col, header in headers.items():
            ws[f"{col}1"] = header
        for row, record in enumerate(records, start=2):
            for col, field in columns.items():
                ws[f"{col}{row}"] = record[field]

    def get_or_create_sheet(self, workbook, sheet_name: str):
        if sheet_name not in workbook.sheetnames:
            workbook.create_sheet(sheet_name)
        return workbook[sheet_name]

    def save(self, data: Dict, name: str, sheet: str, columns: Dict[str, str], headers: Dict[str, str], records: List[Dict]) -> None:
        """Keep an entity's records in data so they can be written and reused by later entities."""
        sheet_headers = {}
        for column, field in columns.items():
            sheet_headers[column] = headers[field]

        data[name] = {
            "sheet": sheet,
            "columns": columns,
            "headers": sheet_headers,
            "records": records,
        }

    def get_records(self, data: Dict, name: str) -> List[Dict]:
        """Get the records of an entity that was already created."""
        if name not in data:
            raise ValueError(f"'{name}' was not created yet, check the order in create_all_data()")
        return data[name]["records"]

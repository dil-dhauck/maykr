import random
from pathlib import Path
from types import ModuleType
from typing import Dict

from openpyxl import load_workbook

from maykr import utils
from maykr.config import Config
from maykr.environments import variables_deqa21
from maykr.generator.body import Body
from maykr.generator.header import Header
from maykr.generator.columns import (
    ADDRESS_COLUMNS,
    APPOINTMENT_COLUMNS,
    COMPANY_COLUMNS,
    CORPORATE_RELATIONSHIP_COLUMNS,
    INDIVIDUAL_COLUMNS,
)


class Filler:
    """
    Fills the template workbook in two steps:

    1. create_all_data()  -> builds the records for every entity and keeps them in self.data
    2. write_all_data()   -> writes everything in self.data into the workbook

    Every entity is saved under a name ("companies", "individuals", ...),
    so any later entity can use it with self.utils.get_records(self.data, "name").
    """

    def __init__(self, environment: ModuleType = variables_deqa21) -> None:
        self.template = Path(__file__).parent / "assets" / "template.xlsx"
        self.workbook = load_workbook(self.template)
        self.utils = utils.Utils()
        self.config = Config()
        self.body = Body(environment)
        self.header = Header()
        self.data: Dict[str, Dict] = {}

    # ------------------------------------------------------------------
    # main entry point
    # ------------------------------------------------------------------

    def fill_all_sheets(self) -> None:
        self.create_all_data()
        self.write_all_data()

    # ------------------------------------------------------------------
    # step 1: create the data
    # ------------------------------------------------------------------

    def create_all_data(self) -> None:
        self.data = {}

        # independent entities
        self.add_companies()
        self.add_addresses()
        self.add_individuals()

        # entities that use the ones above, so they must come after them
        self.add_appointments()             # uses companies + individuals
        self.add_corporate_relationships()  # uses companies,

    def add_companies(self) -> None:
        records = []
        for _ in range(self.config.number_of_companies):
            records.append(self.body.company())

        self.utils.save(
            self.data,
            name="companies",
            sheet="Company Data",
            columns=COMPANY_COLUMNS,
            headers=self.header.company(),
            records=records,
        )

    def add_addresses(self) -> None:
        records = []
        for _ in range(self.config.number_of_addresses):
            records.append(self.body.address())

        self.utils.save(
            self.data,
            name="addresses",
            sheet="New Addresses",
            columns=ADDRESS_COLUMNS,
            headers=self.header.address(),
            records=records,
        )

    def add_individuals(self) -> None:
        records = []
        for _ in range(self.config.number_of_individuals):
            records.append(self.body.individual())

        self.utils.save(
            self.data,
            name="individuals",
            sheet="Individuals",
            columns=INDIVIDUAL_COLUMNS,
            headers=self.header.individual(),
            records=records,
        )

    def add_appointments(self) -> None:
        companies = self.utils.get_records(self.data, "companies")
        individuals = self.utils.get_records(self.data, "individuals")

        # one appointment per company row, with a random individual
        records = []
        for company in companies:
            individual = random.choice(individuals)
            records.append(self.body.appointment(individual, company))

        self.utils.save(
            self.data,
            name="appointments",
            sheet="Appointments",
            columns=APPOINTMENT_COLUMNS,
            headers=self.header.appointment(),
            records=records,
        )

    def add_corporate_relationships(self) -> None:
        companies = self.utils.get_records(self.data, "companies")
        if len(companies) < 2:
            raise ValueError("Corporate relationships need at least two companies")

        records = []
        for _ in range(self.config.number_of_corporate_relationships):
            # two different companies: the first one is the parent, the second one the child
            parent_company, child_company = random.sample(companies, 2)
            records.append(self.body.corporate_relationship(parent_company, child_company))

        self.utils.save(
            self.data,
            name="corporate_relationships",
            sheet="Corporate Relationships",
            columns=CORPORATE_RELATIONSHIP_COLUMNS,
            headers=self.header.corporate_relationship(),
            records=records,
        )

    # ------------------------------------------------------------------
    # step 2: write the data
    # ------------------------------------------------------------------

    def write_all_data(self) -> None:
        if not self.data:
            raise ValueError("No data was created, self.data is empty")

        for entity in self.data.values():
            sheet = self.utils.get_or_create_sheet(self.workbook, entity["sheet"])
            self.utils.write_records(sheet, entity["columns"], entity["headers"], entity["records"])

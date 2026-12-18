import random
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional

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
    COMPANY_MANDATORY_COLUMNS,
    CORPORATE_RELATIONSHIP_COLUMNS,
    INDIVIDUAL_COLUMNS,
    INDIVIDUAL_MANDATORY_COLUMNS,
    SHARE_CLASS_COLUMNS,
)
from maykr.generator.record_types import (
    Address,
    Appointment,
    Company,
    CorporateRelationship,
    Data,
    Individual,
    ShareClass,
)


# every entity maykr can create, in the order they have to be created
ALL_ENTITIES: List[str] = [
    "companies",
    "addresses",
    "individuals",
    "appointments",
    "corporate_relationships",
    "share_classes",
]

# which entities need other entities to exist first
# (if the user did not ask for them, they are created with only their mandatory columns)
DEPENDENCIES: Dict[str, List[str]] = {
    "appointments": ["companies", "individuals"],
    "corporate_relationships": ["companies"],
    "share_classes": ["companies"],
}


class Filler:
    """
    Fills the template workbook in two steps:

    1. create_all_data()  -> builds the records for the chosen entities and keeps them in self.data
    2. write_all_data()   -> writes everything in self.data into the workbook,
                             and removes the template sheets that were not used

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
        self.data: Data = {}

    # ------------------------------------------------------------------
    # main entry point
    # ------------------------------------------------------------------

    def fill_all_sheets(self, entities: Optional[List[str]] = None) -> None:
        self.create_all_data(entities)
        self.write_all_data()

    # ------------------------------------------------------------------
    # step 1: create the data
    # ------------------------------------------------------------------

    def create_all_data(self, entities: Optional[List[str]] = None) -> None:
        """
        entities: the entities the user asked for, e.g. ["appointments"].
        Nothing given -> every entity.
        Dependencies are added automatically, but only with their mandatory columns.
        """
        self.data = {}

        if not entities:
            entities = ALL_ENTITIES

        needed = self.utils.add_dependencies(entities, DEPENDENCIES)

        # independent entities
        if "companies" in needed:
            self.add_companies(only_mandatory="companies" not in entities)
        if "addresses" in needed:
            self.add_addresses()
        if "individuals" in needed:
            self.add_individuals(only_mandatory="individuals" not in entities)

        # entities that use the ones above, so they must come after them
        if "appointments" in needed:
            self.add_appointments()             # uses companies + individuals
        if "corporate_relationships" in needed:
            self.add_corporate_relationships()  # uses companies
        if "share_classes" in needed:
            self.add_share_classes()            # uses companies

    def add_companies(self, only_mandatory: bool = False) -> None:
        columns = COMPANY_COLUMNS
        if only_mandatory:
            columns = COMPANY_MANDATORY_COLUMNS

        records: List[Company] = []
        for _ in range(self.config.number_of_companies):
            records.append(self.body.company())

        self.utils.save(
            self.data,
            name="companies",
            sheet="Company Data",
            columns=columns,
            headers=self.header.company(),
            records=records,
        )

    def add_addresses(self) -> None:
        records: List[Address] = []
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

    def add_individuals(self, only_mandatory: bool = False) -> None:
        columns = INDIVIDUAL_COLUMNS
        if only_mandatory:
            columns = INDIVIDUAL_MANDATORY_COLUMNS

        records: List[Individual] = []
        for _ in range(self.config.number_of_individuals):
            records.append(self.body.individual())

        self.utils.save(
            self.data,
            name="individuals",
            sheet="Individuals",
            columns=columns,
            headers=self.header.individual(),
            records=records,
        )

    def add_appointments(self) -> None:
        companies: List[Company] = self.utils.get_records(self.data, "companies")
        individuals: List[Individual] = self.utils.get_records(self.data, "individuals")

        # one appointment per company row, with a random individual
        records: List[Appointment] = []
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
        companies: List[Company] = self.utils.get_records(self.data, "companies")
        if len(companies) < 2:
            raise ValueError("Corporate relationships need at least two companies")

        records: List[CorporateRelationship] = []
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

    def add_share_classes(self) -> None:
        companies: List[Company] = self.utils.get_records(self.data, "companies")

        # one share class per company row, the company is the issuing company
        records: List[ShareClass] = []
        for company in companies:
            records.append(self.body.share_class(company))

        self.utils.save(
            self.data,
            name="share_classes",
            sheet="Share Classes",
            columns=SHARE_CLASS_COLUMNS,
            headers=self.header.share_class(),
            records=records,
        )

    # ------------------------------------------------------------------
    # step 2: write the data
    # ------------------------------------------------------------------

    def write_all_data(self) -> None:
        if not self.data:
            raise ValueError("No data was created, self.data is empty")

        used_sheets: List[str] = []
        for entity in self.data.values():
            sheet = self.utils.get_or_create_sheet(self.workbook, entity["sheet"])
            self.utils.write_records(sheet, entity["columns"], entity["headers"], entity["records"])
            used_sheets.append(entity["sheet"])

        # the template has Company Data, New Addresses and Individuals,
        # drop the ones we did not fill
        self.utils.remove_unused_sheets(self.workbook, used_sheets)

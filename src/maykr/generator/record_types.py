"""
Types for everything maykr builds.

Records are still plain dicts at runtime, these TypedDicts only describe
which fields each entity has, so the editor can autocomplete record["..."]
and catch typos.

Optional fields are " " when empty, that's why some of them are Union[..., str].
When you add a field to body.py, add it here too.
"""
from datetime import date
from decimal import Decimal
from typing import Dict, Sequence, TypedDict, Union


# ----------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------

Columns = Dict[str, str]  # Excel column -> field,  e.g. {"A": "company_id"}
Headers = Dict[str, str]  # field -> header text,   e.g. {"company_id": "Entity ID"}


# ----------------------------------------------------------------------
# records (one row in a sheet)
# ----------------------------------------------------------------------

class Company(TypedDict):
    # general company data
    company_id: str  # mandatory for appointments, not mando for company create
    company_name: str  # mandatory
    country_code: str  # mandatory
    area: str
    registration_number: str  # mandatory
    incorporation_date: str
    status: str
    email: str
    date_of_dissolved: str
    event_date: str
    company_type: str
    # connected addresses
    registered_office_address1: str
    registered_office_address2: str
    registered_office_post_town: str
    registered_office_post_code: str
    trading_at_address1: str
    trading_at_address2: str
    trading_at_post_town: str
    trading_at_post_code: str
    # other stuff
    udf_text: str
    security_group: str
    additional_info: str
    user_group: str


class Address(TypedDict):
    address_reference_number: str
    street_address: str  # mandatory
    secondary_address: str
    third_address: str
    town_city: str  # mandatory
    area: str
    country_code: str  # mandatory
    postcode: str  # mandatory
    latitude: Union[Decimal, str]
    longitude: Union[Decimal, str]
    is_global: str
    additional_info: str
    address_type: str


class Individual(TypedDict):
    first_name: str  # mandatory
    last_name: str  # mandatory
    display_as: str  # mandatory
    entity_reference: int  # mandatory for appointments
    title: str
    salutation: str
    honours: str
    occupation: str
    nationality: str
    date_of_birth: date
    date_of_death: str
    nationality_identification: str
    passport_number: str
    country_code: str
    area: str
    previous_name: str
    security_group: str
    file_reference: str
    partner_id: str
    managed_by: str
    is_historic: str
    # connected addresses
    individual_address1: str  # mandatory
    individual_address2: str
    individual_city: str  # mandatory
    individual_postcode: str  # mandatory


class Appointment(TypedDict):
    company_id: str  # mandatory, links to the company
    appointment_date: str  # mandatory
    board_meeting_date: str  # mandatory
    consent_to_act: str
    does_not_attend_meetings: str
    appointment_notes: str
    show_notes_on_register: str
    entity_id: int  # mandatory, links to the individual (entity_reference)
    appointment_type_id: str  # mandatory
    job_title: str
    appointment_group_id: str
    appointment_level: str
    appointment_status_id: str
    appointment_reminder_date: str
    # tracking status
    tracking_status_id: str  # mandatory
    tracking_assigned_to_id: str
    tracking_reminder_date: str
    tracking_notes: str


class CorporateRelationship(TypedDict):
    from_entity_id: str  # mandatory, parent company_id
    child_entity_id: str  # mandatory, child company_id
    corporate_relationship_type_id: str  # mandatory
    corporate_structure_id: str  # mandatory
    control: Union[float, str]
    control_by: str
    priority: str
    description: str
    from_date: date  # mandatory
    to_date: Union[date, str]
    # tracking status
    tracking_status_id: str  # mandatory
    tracking_assigned_to_id: str
    tracking_reminder_date: str
    tracking_notes: str


class ShareClass(TypedDict):
    # main details
    company_id: str  # mandatory, issuing company
    share_class_name: str  # mandatory
    share_class_code: str
    share_type: str
    currency_id: str
    event_date: str  # mandatory
    board_meeting_date: str
    # total shares
    authorised_shares: Union[int, str]
    authorised_unlimited: str
    issued_shares: Union[int, str]
    issued_shares_cash: Union[int, str]
    issued_shares_non_cash: Union[int, str]
    # capital
    nominal_value: Union[float, str]
    no_nominal_value: str
    authorised_capital: Union[float, str]
    issued_capital: Union[float, str]
    non_capital: str
    capital_weighting: Union[float, str]
    # voting
    non_voting: str
    votes_per_share: Union[int, str]
    weighting: Union[float, str]
    # partly paid
    is_partly_paid: str
    partly_paid_nominal_value_due: Union[float, str]
    partly_paid_premium_due: Union[float, str]
    whole_premium: str
    call_made_date: str
    # rights and register
    rights_description: str
    show_shareholders_on_register: str
    apply_category_numbering: str
    share_class_reference_number: Union[int, str]
    share_event_label: str
    # resolution
    resolution_form: str
    meeting_notice_date: str
    meeting_date: str
    meeting_time: str
    # notes
    notes: str
    show_notes_on_register: str
    # tracking status
    tracking_status_id: str  # mandatory
    tracking_assigned_to_id: str
    tracking_reminder_date: str
    tracking_notes: str


# any one of the records above
Record = Union[Company, Address, Individual, Appointment, CorporateRelationship, ShareClass]


# ----------------------------------------------------------------------
# what Filler keeps in self.data
# ----------------------------------------------------------------------

class EntityData(TypedDict):
    sheet: str  # sheet name, e.g. "Company Data"
    columns: Columns
    headers: Dict[str, str]  # Excel column -> header text, e.g. {"A": "Entity ID"}
    records: Sequence[Record]


Data = Dict[str, EntityData]  # entity name -> its data, e.g. {"companies": {...}}

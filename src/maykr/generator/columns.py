"""Which field goes into which Excel column, per entity."""
from maykr.generator.record_types import Columns


COMPANY_COLUMNS: Columns = {
    # general company data
    "A": "company_id",  # mandatory for appointments, not mando for company create
    "B": "company_name",  # mandatory
    "C": "country_code",  # mandatory
    "D": "area",
    "E": "registration_number", # mandatory
    "F": "incorporation_date",
    "G": "status",
    "H": "email",
    "I": "date_of_dissolved",
    "J": "event_date",
    "K": "company_type",
    # connected addresses
    "L": "registered_office_address1",
    "M": "registered_office_address2",
    "N": "registered_office_post_town",
    "O": "registered_office_post_code",
    "P": "trading_at_address1",
    "Q": "trading_at_address2",
    "R": "trading_at_post_town",
    "S": "trading_at_post_code",
    # other stuff
    "T": "udf_text",
    "U": "security_group",
    "V": "user_group",
}

# appointments have their own "Appointments" sheet,
# company_id links each appointment to its company
APPOINTMENT_COLUMNS: Columns = {
    "A": "company_id",  # mandatory, links to the company
    "B": "appointment_date",  # mandatory
    "C": "board_meeting_date",
    "D": "consent_to_act",
    "E": "does_not_attend_meetings",
    "F": "appointment_notes",
    "G": "show_notes_on_register",
    "H": "entity_id",
    "I": "appointment_type_id",  # mandatory
    "J": "job_title",
    "K": "appointment_group_id",
    "L": "appointment_level",
    "M": "appointment_status_id",  # mandatory
    "N": "appointment_reminder_date",
    # tracking status
    "O": "tracking_status_id",
    "P": "tracking_assigned_to_id",
    "Q": "tracking_reminder_date",
    "R": "tracking_notes",
}

ADDRESS_COLUMNS: Columns = {
    "A": "address_reference_number",
    "B": "street_address",  # mandatory
    "C": "secondary_address",
    "D": "third_address",
    "E": "town_city",  # mandatory
    "F": "area",
    "G": "country_code",  # mandatory
    "H": "postcode",  # mandatory
    "I": "latitude",
    "J": "longitude",
    "K": "is_global",
    "L": "address_type",
}

INDIVIDUAL_COLUMNS: Columns = {
    "A": "first_name",  # mandatory
    "B": "last_name",  # mandatory
    "C": "display_as",  # mandatory
    "D": "entity_reference",
    "E": "title",
    "F": "salutation",
    "G": "honours",
    "H": "occupation",
    "I": "nationality",
    "J": "date_of_birth",
    "K": "date_of_death",
    "L": "nationality_identification",
    "M": "passport_number",
    "N": "country_code",
    "O": "area",
    "P": "previous_name",
    "Q": "security_group",
    "R": "file_reference",
    "S": "partner_id",
    "T": "managed_by",
    "U": "is_historic",
    # connected addresses
    "V": "individual_address1",  # mandatory
    "W": "individual_address2",
    "X": "individual_city",  # mandatory
    "Y": "individual_postcode",  # mandatory
}

CORPORATE_RELATIONSHIP_COLUMNS: Columns = {
    "A": "from_entity_id",  # mandatory, parent company_id
    "B": "child_entity_id",  # mandatory, child company_id
    "C": "corporate_relationship_type_id",  # mandatory
    "D": "corporate_structure_id",  # mandatory
    "E": "control",
    "F": "control_by",
    "G": "priority",
    "H": "description",
    "I": "from_date",  # mandatory when actioned
    "J": "to_date",
    # tracking status
    "K": "tracking_status_id",  # mandatory
    "L": "tracking_assigned_to_id",
    "M": "tracking_reminder_date",
    "N": "tracking_notes",
}


# ----------------------------------------------------------------------
# mandatory-only column maps
#
# used when an entity is only created because another entity needs it,
# e.g. "maykr create deqa021 --appointment" also makes a Company Data and an
# Individuals sheet, but with only these columns
# ----------------------------------------------------------------------

COMPANY_MANDATORY_COLUMNS: Columns = {
    "A": "company_id",  # links appointments / corporate relationships to the company
    "B": "company_name",
    "C": "country_code",
    "D": "registration_number",
}

INDIVIDUAL_MANDATORY_COLUMNS: Columns = {
    "A": "entity_reference",  # links appointments to the individual
    "B": "first_name",
    "C": "last_name",
    "D": "display_as",
    "E": "individual_address1",
    "F": "individual_city",
    "G": "individual_postcode",
}

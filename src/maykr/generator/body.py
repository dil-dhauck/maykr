from datetime import date, timedelta
import datetime
from types import ModuleType

from faker import Faker

from maykr.environments import variables_deqa21
from maykr.generator.record_types import Address, Appointment, Company, CorporateRelationship, Individual
from maykr.utils import Utils


class Body:

    def __init__(self, environment: ModuleType = variables_deqa21) -> None:
        self.fake = Faker()
        self.utils = Utils()
        self.variables = environment

    def company(self) -> Company:
        return {
            # general company data
            "company_id": self.utils.number(), #mandatory for appointments, not mando for company create
            "company_name": f"test company {self.fake.company()}", #mandatory
            "country_code": self.utils.pick_random(self.variables.COUNTRIES), #mandatory
            "area": self.utils.pick_random([self.utils.pick_random(self.variables.SUBCOUNTRIES), " "]),
            "registration_number": self.utils.number(), #mandatory
            "incorporation_date": "1965-01-01",
            "status": self.utils.pick_random([self.utils.pick_random(self.variables.COMPANY_STATUSES), " "]),
            "email": self.utils.pick_random([self.fake.email(), " "]),
            "date_of_dissolved": self.utils.random_date(),
            "event_date": self.utils.random_date(),
            "company_type": self.utils.pick_random([self.utils.pick_random(self.variables.COMPANY_TYPES), " "]),

            # connected addresses
            "registered_office_address1": self.fake.street_address(),
            "registered_office_address2": self.fake.street_address(),
            "registered_office_post_town": self.fake.city(),
            "registered_office_post_code": self.fake.postcode(),
            "trading_at_address1": self.fake.street_address(),
            "trading_at_address2": self.fake.street_address(),
            "trading_at_post_town": self.fake.city(),
            "trading_at_post_code": self.fake.postcode(),

            # other stuff
            "udf_text": self.fake.text(max_nb_chars=29),
            "security_group": self.utils.pick_random([self.utils.pick_random(self.variables.SECURITY_GROUPS), " "]),
            "additional_info": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
            "user_group": self.utils.pick_random([self.utils.pick_random(self.variables.USER_GROUP_OPTIONS), " "]),
            }

    def address(self) -> Address:
        return {
            "address_reference_number": self.utils.pick_random([self.utils.number(), " "]),
            "street_address": self.fake.street_address(), #mandatory
            "secondary_address": self.utils.pick_random([self.fake.street_address(), " "]),
            "third_address": self.utils.pick_random([self.fake.street_address(), " "]),
            "town_city": self.fake.city(), #mandatory
            "area": self.utils.pick_random([self.utils.pick_random(self.variables.SUBCOUNTRIES), " "]),
            "country_code": self.utils.pick_random(self.variables.COUNTRIES), #mandatory
            "postcode": self.fake.postcode(), #mandatory
            "latitude": self.utils.pick_random([self.fake.latitude(), " "]),
            "longitude": self.utils.pick_random([self.fake.longitude(), " "]),
            "is_global": self.utils.pick_random(["Yes", "True"]),
            "additional_info": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
            "address_type": self.utils.pick_random([self.utils.pick_random(self.variables.ADDRESS_TYPES), " "]),
            }

    def individual(self) -> Individual:
        return {
            "first_name": f"test {self.fake.first_name()}", #mandatory
            "last_name": self.fake.last_name(), #mandatory
            "display_as": self.utils.pick_random(['FORENAMES_SURNAME ("Jane Smith")', 'SURNAME_FORENAMES ("Smith, Jane")']), #mandatory
            "entity_reference": self.fake.unique.random_int(min=100000, max=999999), #mandatory for appointments
            "title": self.utils.pick_random(["Mr","Mrs","Dr","Dame", "Sir", " "]),
            "salutation": self.utils.pick_random(["Dear Jane", "Dear Dr Smith", " "]),
            "honours": self.utils.pick_random(["QC", "FCA", "OBE", "CBE", " "]),
            "occupation": self.fake.job(),
            "nationality": self.utils.pick_random(self.variables.NATIONALITY_OPTIONS),
            "date_of_birth": self.fake.date_of_birth(minimum_age=18, maximum_age=90),
            "date_of_death": " ",
            "nationality_identification": self.utils.pick_random([self.utils.number(), " "]),
            "passport_number": self.utils.pick_random([self.utils.number(), " "]),
            "country_code": self.utils.pick_random(self.variables.COUNTRIES),
            "area": self.utils.pick_random([self.utils.pick_random(self.variables.SUBCOUNTRIES)," "]),
            "previous_name": self.utils.pick_random([self.fake.name(), " "]),
            "security_group": self.utils.pick_random([self.utils.pick_random(self.variables.SECURITY_GROUPS), " "]),
            "file_reference": self.utils.pick_random([self.utils.number(), " "]),
            "partner_id": self.utils.pick_random([self.utils.pick_random(self.variables.DIVISION_PARTNER_OPTIONS), " "]),
            "managed_by": self.utils.pick_random(self.variables.MANAGED_BY_OPTIONS),
            "is_historic": self.utils.pick_random(["Yes", "True", "No", "False", " "]),

            #connected addresses
            "individual_address1": self.fake.street_address(), #mandatory
            "individual_address2": self.utils.pick_random([self.fake.street_address(), " "]),
            "individual_city": self.fake.city(), #mandatory
            "individual_postcode": self.fake.postcode(), #mandatory
            }

    def appointment(self, individual: Individual, company: Company) -> Appointment:
        return {
            "company_id": company["company_id"], #mandatory, links the appointment to its company
            "appointment_date": str(self.fake.date_between(start_date=individual["date_of_birth"] + timedelta(days=18 * 365), end_date=date.today())), #mandatory
            "board_meeting_date": self.utils.random_date(is_mandatory=True), #mandatory
            "consent_to_act": self.utils.random_bool(),
            "does_not_attend_meetings": self.utils.random_bool(),
            "appointment_notes": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
            "show_notes_on_register": self.utils.random_bool(),
            "entity_id": individual["entity_reference"], #mandatory
            "appointment_type_id": self.utils.pick_random(self.variables.POSITIONS), #mandatory
            "job_title": self.utils.pick_random([self.fake.job(), " "]),
            "appointment_group_id": self.utils.pick_random([self.utils.pick_random(self.variables.APPOINTMENT_GROUPS), " "]),
            "appointment_level": self.utils.pick_random(["1", "2", " "]),
            "appointment_status_id": self.utils.pick_random([self.utils.pick_random(self.variables.APPOINTMENT_STATUSES), " "]),
            "appointment_reminder_date": self.utils.random_date(),
            "tracking_status_id": self.utils.pick_random(self.variables.TRACKING_STATUSES), #mandatory
            "tracking_assigned_to_id": self.utils.pick_random([self.utils.pick_random(self.variables.USER_NAMES), " "]),
            "tracking_reminder_date": self.utils.random_date(),
            "tracking_notes": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
        }

    def corporate_relationship(self, parent_company: Company, child_company: Company) -> CorporateRelationship:
        return {
            "from_entity_id": parent_company["company_id"], #mandatory
            "child_entity_id": child_company["company_id"], #mandatory
            "corporate_relationship_type_id": self.utils.pick_random(self.variables.CORPORATE_RELATIONSHIP_TYPES), #mandatory
            "corporate_structure_id": self.utils.pick_random(self.variables.CORPORATE_STRUCTURES), #mandatory
            "control": self.utils.pick_random([self.fake.pyfloat(min_value=1, max_value=100, right_digits=2), " "]),
            "control_by": self.utils.pick_random([self.utils.pick_random(self.variables.CONTROL_BY), " "]),
            "priority": self.utils.pick_random([self.utils.pick_random(self.variables.PRIORITY), " "]),
            "description": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
            "from_date": self.fake.date_between(start_date="-5y", end_date="today"), #mandatory
            "to_date": self.utils.pick_random([self.fake.date_between(start_date="+1y", end_date="+10y"), " "]),
            "tracking_status_id": self.utils.pick_random(self.variables.TRACKING_STATUSES), #mandatory
            "tracking_assigned_to_id": self.utils.pick_random([self.utils.pick_random(self.variables.USER_NAMES), " "]),
            "tracking_reminder_date": self.utils.random_date(),
            "tracking_notes": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
        }


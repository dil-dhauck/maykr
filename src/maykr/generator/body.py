from datetime import date, timedelta
import random
from types import ModuleType
from typing import Union

from faker import Faker

from maykr.environments import variables_deqa21
from maykr.generator.record_types import Address, Appointment, Company, CorporateRelationship, Individual, ShareClass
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

    def share_class(self, company: Company) -> ShareClass:
        # name, code and share type that belong together
        name, code, share_type = random.choice([
            ("Ordinary Shares", "ORD", "Common"),
            ("Ordinary Shares", "ORD", "Ordinary"),
            ("Preference Shares", "PREF", "Preferred"),
            ("Preference Shares", "PREF", "Preference"),
            ("Redeemable Preference Shares", "RPREF", "Preferred"),
            ("Deferred Shares", "DEF", "Deferred"),
            ("Class A Shares", "A", "Common"),
            ("Class B Shares", "B", "Other"),
        ])

        # capital: par value (nominal value + authorised / issued shares)
        # or no par value (authorised / issued capital), never both in one row
        authorised_unlimited = self.utils.random_bool()
        no_nominal_value = self.utils.random_bool()
        nominal_value: Union[float, str] = " "
        authorised_capital: Union[float, str] = " "
        issued_capital: Union[float, str] = " "
        authorised_shares: Union[int, str] = " "
        issued_shares: Union[int, str] = " "
        issued_shares_cash: Union[int, str] = " "
        issued_shares_non_cash: Union[int, str] = " "
        if no_nominal_value in ["Yes", "True"]:
            authorised_capital = self.fake.pyfloat(min_value=100000, max_value=1000000, right_digits=2)
            issued_capital = self.fake.pyfloat(min_value=1, max_value=100000, right_digits=2)
        else:
            nominal_value = random.choice([1.00, 0.50, 0.10, 0.01])
            # unlimited -> no authorised number, otherwise issued <= authorised
            if authorised_unlimited in ["Yes", "True"]:
                number_of_issued = self.fake.random_int(min=1, max=100000)
            else:
                number_of_authorised = self.fake.random_int(min=1000, max=1000000)
                number_of_issued = self.fake.random_int(min=1, max=number_of_authorised)
                authorised_shares = number_of_authorised
            issued_shares = number_of_issued
            # cash + non-cash = issued, sometimes left empty
            if random.choice([True, False]):
                number_for_cash = self.fake.random_int(min=0, max=number_of_issued)
                issued_shares_cash = number_for_cash
                issued_shares_non_cash = number_of_issued - number_for_cash

        # non-capital -> capital weighting 0
        non_capital = self.utils.random_bool()
        capital_weighting: Union[float, str] = self.utils.pick_random([1.0, 0.5, " "])
        if non_capital in ["Yes", "True"]:
            capital_weighting = 0.0

        # non-voting -> votes per share and voting weighting 0
        non_voting = self.utils.random_bool()
        votes_per_share: Union[int, str] = self.utils.pick_random([1, 10, " "])
        weighting: Union[float, str] = self.utils.pick_random([1.0, " "])
        if non_voting in ["Yes", "True"]:
            votes_per_share = 0
            weighting = 0.0

        # partly paid fields are only filled when the shares are partly paid
        is_partly_paid = self.utils.random_bool()
        partly_paid_nominal_value_due: Union[float, str] = " "
        partly_paid_premium_due: Union[float, str] = " "
        whole_premium = " "
        call_made_date = " "
        if is_partly_paid in ["Yes", "True"]:
            partly_paid_nominal_value_due = random.choice([0.50, 0.25, 0.10])
            partly_paid_premium_due = self.utils.pick_random([0.25, 0.10, " "])
            whole_premium = self.utils.random_bool()
            call_made_date = self.utils.random_date()

        # notice date and meeting time are only used for resolutions passed at a meeting
        resolution_form = self.utils.pick_random([
            "Written form",
            "Notice resolution minutes",
            "Short notice resolution minutes",
            " ",
        ])
        meeting_notice_date = " "
        meeting_time = " "
        if resolution_form in ["Notice resolution minutes", "Short notice resolution minutes"]:
            meeting_notice_date = self.utils.random_date()
            meeting_time = self.utils.pick_random(["10:00", "14:30", "09:15", " "])

        return {
            # main details
            "company_id": company["company_id"], #mandatory, links the share class to its issuing company
            "share_class_name": name, #mandatory
            "share_class_code": self.utils.pick_random([code, " "]),
            "share_type": self.utils.pick_random([share_type, " "]),
            "currency_id": self.utils.pick_random([self.utils.pick_random(self.variables.CURRENCIES), " "]),
            "event_date": self.utils.random_date(is_mandatory=True), #mandatory
            "board_meeting_date": self.utils.random_date(),
            # total shares
            "authorised_shares": authorised_shares,
            "authorised_unlimited": authorised_unlimited,
            "issued_shares": issued_shares,
            "issued_shares_cash": issued_shares_cash,
            "issued_shares_non_cash": issued_shares_non_cash,
            # capital
            "nominal_value": nominal_value,
            "no_nominal_value": no_nominal_value,
            "authorised_capital": authorised_capital,
            "issued_capital": issued_capital,
            "non_capital": non_capital,
            "capital_weighting": capital_weighting,
            # voting
            "non_voting": non_voting,
            "votes_per_share": votes_per_share,
            "weighting": weighting,
            # partly paid
            "is_partly_paid": is_partly_paid,
            "partly_paid_nominal_value_due": partly_paid_nominal_value_due,
            "partly_paid_premium_due": partly_paid_premium_due,
            "whole_premium": whole_premium,
            "call_made_date": call_made_date,
            # rights and register
            "rights_description": self.utils.pick_random([self.fake.text(max_nb_chars=200), " "]),
            "show_shareholders_on_register": self.utils.random_bool(),
            "apply_category_numbering": self.utils.random_bool(),
            "share_class_reference_number": self.utils.pick_random([self.fake.random_int(min=1, max=20), " "]),
            "share_event_label": self.utils.pick_random(["NEWCLASS", "NEW CLASS", "CREATE", " "]), # max 12 characters
            # resolution
            "resolution_form": resolution_form,
            "meeting_notice_date": meeting_notice_date,
            "meeting_date": self.utils.random_date(),
            "meeting_time": meeting_time,
            # notes
            "notes": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
            "show_notes_on_register": self.utils.random_bool(),
            # tracking status
            "tracking_status_id": self.utils.pick_random(self.variables.TRACKING_STATUSES), #mandatory
            "tracking_assigned_to_id": self.utils.pick_random([self.utils.pick_random(self.variables.USER_NAMES), " "]),
            "tracking_reminder_date": self.utils.random_date(),
            "tracking_notes": self.utils.pick_random([self.fake.text(max_nb_chars=50), " "]),
        }

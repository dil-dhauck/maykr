from maykr.assets import synonyms
from maykr.generator.record_types import Headers

from maykr.utils import Utils


class Header:

    def __init__(self) -> None:
        self.utils = Utils()

    def company(self) -> Headers:
        return {
            # general company data
            "company_id": (self.utils.pick_header(synonyms.COMPANY_ID_HEADERS)),
            "company_name": (self.utils.pick_header(synonyms.COMPANY_NAME_HEADERS)),
            "country_code": (self.utils.pick_header(synonyms.COUNTRY_CODE_HEADERS)),
            "area": (self.utils.pick_header(synonyms.AREA_HEADERS)),
            "registration_number": (self.utils.pick_header(synonyms.COMPANY_REGISTRATION_HEADERS)),
            "incorporation_date": (self.utils.pick_header(synonyms.COMPANY_INCORPORATION_DATE_HEADERS)),
            "status": (self.utils.pick_header(synonyms.COMPANY_STATUS_HEADERS)),
            "email": (self.utils.pick_header(synonyms.COMPANY_EMAIL_HEADERS)),
            "date_of_dissolved": (self.utils.pick_header(synonyms.DATE_OF_DISSOLVED_HEADERS)),
            "event_date": (self.utils.pick_header(synonyms.EVENT_DATE_HEADERS)),
            "company_type": (self.utils.pick_header(synonyms.COMPANY_TYPE_HEADERS)),
            # connected addresses
            "registered_office_address1": (self.utils.pick_header(synonyms.REGISTERED_OFFICE_ADDRESS1_HEADERS)),
            "registered_office_address2": (self.utils.pick_header(synonyms.REGISTERED_OFFICE_ADDRESS2_HEADERS)),
            "registered_office_post_town": (self.utils.pick_header(synonyms.REG_OFFICE_POST_TOWN_HEADERS)),
            "registered_office_post_code": (self.utils.pick_header(synonyms.REG_OFFICE_POST_CODE)),
            "trading_at_address1": (self.utils.pick_header(synonyms.TRADING_AT_ADDRESS1_HEADERS)),
            "trading_at_address2": (self.utils.pick_header(synonyms.TRADING_AT_ADDRESS2_HEADERS)),
            "trading_at_post_town": (self.utils.pick_header(synonyms.TRADING_AT_POST_TOWN_HEADERS)),
            "trading_at_post_code": (self.utils.pick_header(synonyms.TRADING_AT_POST_CODE)),
            # other stuff
            "udf_text": (self.utils.pick_header(synonyms.UDF_TEXT_HEADERS)),
            "security_group": (self.utils.pick_header(synonyms.SECURITY_GROUP_HEADERS)),
            # "additional_info": (self.utils.pick_header(synonyms.ADDITIONAL_INFO_HEADERS)),
            "user_group": (self.utils.pick_header(synonyms.USER_GROUP_HEADERS)),
           }

    def address(self) -> Headers:
        return {
            "address_reference_number": (self.utils.pick_header(synonyms.ADDRESS_REFERENCE_NUMBER_HEADERS)),
            "street_address": (self.utils.pick_header(synonyms.STREET_ADDRESS_HEADERS)),
            "secondary_address": (self.utils.pick_header(synonyms.SECONDARY_ADDRESS_HEADERS)),
            "third_address": (self.utils.pick_header(synonyms.THIRD_ADDRESS_HEADERS)),
            "town_city": (self.utils.pick_header(synonyms.TOWN_CITY_HEADERS)),
            "area": (self.utils.pick_header(synonyms.AREA_HEADERS)),
            "country_code": (self.utils.pick_header(synonyms.COUNTRY_CODE_HEADERS)),
            "postcode": (self.utils.pick_header(synonyms.POSTCODE_HEADERS)),
            "latitude": (self.utils.pick_header(synonyms.LATITUDE_HEADERS)),
            "longitude": (self.utils.pick_header(synonyms.LONGITUDE_HEADERS)),
            "is_global": (self.utils.pick_header(synonyms.ADDRESS_IS_GLOBAL)),
            # "additional_info": (self.utils.pick_header(synonyms.ADDITIONAL_INFO_HEADERS)),
            "address_type": (self.utils.pick_header(synonyms.ADDRESS_TYPE_HEADERS)),
           }

    def individual(self) -> Headers:
        return {
            "first_name": (self.utils.pick_header(synonyms.FORENAME_HEADERS)),
            "last_name": (self.utils.pick_header(synonyms.SURNAME_HEADERS)),
            "display_as": (self.utils.pick_header(synonyms.DISPLAY_AS_HEADERS)),
            "entity_reference": (self.utils.pick_header(synonyms.ENTITY_REFERENCE_HEADERS)),
            "title": (self.utils.pick_header(synonyms.TITLE_HEADERS)),
            "salutation": (self.utils.pick_header(synonyms.SALUTATION_HEADERS)),
            "honours": (self.utils.pick_header(synonyms.HONOURS_HEADERS)),
            "occupation": (self.utils.pick_header(synonyms.OCCUPATION_HEADERS)),
            "nationality": (self.utils.pick_header(synonyms.NATIONALITY_HEADERS)),
            "date_of_birth": (self.utils.pick_header(synonyms.DATE_OF_BIRTH_HEADERS)),
            "date_of_death": (self.utils.pick_header(synonyms.DATE_OF_DEATH_HEADERS)),
            "nationality_identification": (self.utils.pick_header(synonyms.NATIONALITY_IDENTIFICATION_HEADERS)),
            "passport_number": (self.utils.pick_header(synonyms.PASSPORT_NUMBER_HEADERS)),
            "country_code": (self.utils.pick_header(synonyms.COUNTRY_CODE_HEADERS)),
            "area": (self.utils.pick_header(synonyms.AREA_HEADERS)),
            "previous_name": (self.utils.pick_header(synonyms.PREVIOUS_NAME_HEADERS)),
            "security_group": (self.utils.pick_header(synonyms.SECURITY_GROUP_HEADERS)),
            "file_reference": (self.utils.pick_header(synonyms.FILE_REFERENCE_HEADERS)),
            "partner_id": (self.utils.pick_header(synonyms.PARTNER_ID_HEADERS)),
            "managed_by": (self.utils.pick_header(synonyms.MANAGED_BY_HEADERS)),
            "is_historic": (self.utils.pick_header(synonyms.IS_HISTORIC)),
            #connected addresses
            "individual_address1": (self.utils.pick_header(synonyms.INDIVIDUAL_ADDRESS1_HEADERS)),
            "individual_address2": (self.utils.pick_header(synonyms.INDIVIDUAL_ADDRESS2_HEADERS)),
            "individual_city": (self.utils.pick_header(synonyms.INDIVIDUAL_CITY_HEADERS)),
            "individual_postcode": (self.utils.pick_header(synonyms.INDIVIDUAL_POSTCODE_HEADERS)),
           }

    def appointment(self) -> Headers:
        return {
            "company_id": (self.utils.pick_header(synonyms.COMPANY_ID_HEADERS)),
            "appointment_date": (self.utils.pick_header(synonyms.APPOINTMENT_DATE_HEADERS)),
            "board_meeting_date": (self.utils.pick_header(synonyms.BOARD_MEETING_DATE_HEADERS)),
            "consent_to_act": (self.utils.pick_header(synonyms.CONSENT_TO_ACT_HEADERS)),
            "does_not_attend_meetings": (self.utils.pick_header(synonyms.DOES_NOT_ATTEND_MEETINGS_HEADERS)),
            "appointment_notes": (self.utils.pick_header(synonyms.APPOINTMENT_NOTES_HEADERS)),
            "show_notes_on_register": (self.utils.pick_header(synonyms.SHOW_NOTES_ON_REGISTER_HEADERS)),
            "entity_id": (self.utils.pick_header(synonyms.ENTITY_REFERENCE_HEADERS)),
            "appointment_type_id": (self.utils.pick_header(synonyms.APPOINTMENT_TYPE_ID_HEADERS)),
            "job_title": (self.utils.pick_header(synonyms.JOB_TITLE_HEADERS)),
            "appointment_group_id": (self.utils.pick_header(synonyms.APPOINTMENT_GROUP_ID_HEADERS)),
            "appointment_level": (self.utils.pick_header(synonyms.APPOINTMENT_LEVEL_HEADERS)),
            "appointment_status_id": (self.utils.pick_header(synonyms.APPOINTMENT_STATUS_ID_HEADERS)),
            "appointment_reminder_date": (self.utils.pick_header(synonyms.REMINDER_DATE_HEADERS)),
            # "alternate_to_entity_id": (self.utils.pick_header(synonyms.ALTERNATE_TO_ENTITY_ID_HEADERS)), #Next iteration
            # tracking status
            "tracking_status_id": (self.utils.pick_header(synonyms.TRACKING_STATUS_ID_HEADERS)),
            "tracking_assigned_to_id": (self.utils.pick_header(synonyms.ASSIGNED_TO_HEADERS)),
            "tracking_reminder_date": (self.utils.pick_header(synonyms.TRACKING_STATUS_REMINDER_DATE_HEADERS)),
            "tracking_notes": (self.utils.pick_header(synonyms.TRACKING_NOTES_HEADERS)),
            # workflow status
            "workflow_code": (self.utils.pick_header(synonyms.WORKFLOW_CODE_HEADERS)),
            "workflow_stage": (self.utils.pick_header(synonyms.WORKFLOW_STAGE_HEADERS)),
            "workflow_assigned_to_id": (self.utils.pick_header(synonyms.ASSIGNED_TO_ID_HEADERS)),
            "workflow_due_date": (self.utils.pick_header(synonyms.DUE_DATE_HEADERS_HEADERS)),
            }

    def corporate_relationship(self) -> Headers:
        return {
            "from_entity_id": (self.utils.pick_header(synonyms.FROM_ENTITY_ID_HEADERS)),
            "child_entity_id": (self.utils.pick_header(synonyms.CHILD_ENTITY_ID_HEADERS)),
            "corporate_relationship_type_id": (self.utils.pick_header(synonyms.CORPORATE_RELATIONSHIP_ID_HEADERS)),
            "corporate_structure_id": (self.utils.pick_header(synonyms.CORPORATE_STRUCTURE_ID)),
            "control": (self.utils.pick_header(synonyms.CONTROL_HEADERS)),
            "control_by": (self.utils.pick_header(synonyms.CONTROL_BY_HEADERS)),
            "priority": (self.utils.pick_header(synonyms.PRIORITY_HEADERS)),
            "description": (self.utils.pick_header(synonyms.DESCRIPTION_HEADERS)),
            "from_date": (self.utils.pick_header(synonyms.FROM_DATE_HEADERS)),
            "to_date": (self.utils.pick_header(synonyms.TO_DATE_HEADERS)),
            "tracking_status_id": (self.utils.pick_header(synonyms.TRACKING_STATUS_ID_HEADERS)),
            "tracking_assigned_to_id": (self.utils.pick_header(synonyms.ASSIGNED_TO_HEADERS)),
            "tracking_reminder_date": (self.utils.pick_header(synonyms.REMINDER_DATE_HEADERS)),
            "tracking_notes": (self.utils.pick_header(synonyms.TRACKING_NOTES_HEADERS)),
                }

    def share_class(self) -> Headers:
        return {
            # main details
            "company_id": (self.utils.pick_header(synonyms.ISSUING_COMPANY_HEADERS)),
            "share_class_name": (self.utils.pick_header(synonyms.SHARE_CLASS_NAME_HEADERS)),
            "share_class_code": (self.utils.pick_header(synonyms.SHARE_CLASS_CODE_HEADERS)),
            "share_type": (self.utils.pick_header(synonyms.SHARE_TYPE_HEADERS)),
            "currency_id": (self.utils.pick_header(synonyms.SHARE_CURRENCY_HEADERS)),
            "event_date": (self.utils.pick_header(synonyms.SHARE_CLASS_EVENT_DATE_HEADERS)),
            "board_meeting_date": (self.utils.pick_header(synonyms.SHARE_CLASS_BOARD_MEETING_DATE_HEADERS)),
            # total shares
            "authorised_shares": (self.utils.pick_header(synonyms.AUTHORISED_SHARES_HEADERS)),
            "authorised_unlimited": (self.utils.pick_header(synonyms.AUTHORISED_UNLIMITED_HEADERS)),
            "issued_shares": (self.utils.pick_header(synonyms.ISSUED_SHARES_HEADERS)),
            "issued_shares_cash": (self.utils.pick_header(synonyms.ISSUED_SHARES_CASH_HEADERS)),
            "issued_shares_non_cash": (self.utils.pick_header(synonyms.ISSUED_SHARES_NON_CASH_HEADERS)),
            # capital
            "nominal_value": (self.utils.pick_header(synonyms.NOMINAL_VALUE_HEADERS)),
            "no_nominal_value": (self.utils.pick_header(synonyms.NO_NOMINAL_VALUE_HEADERS)),
            "authorised_capital": (self.utils.pick_header(synonyms.AUTHORISED_CAPITAL_HEADERS)),
            "issued_capital": (self.utils.pick_header(synonyms.ISSUED_CAPITAL_HEADERS)),
            "non_capital": (self.utils.pick_header(synonyms.NON_CAPITAL_HEADERS)),
            "capital_weighting": (self.utils.pick_header(synonyms.CAPITAL_WEIGHTING_HEADERS)),
            # voting
            "non_voting": (self.utils.pick_header(synonyms.NON_VOTING_HEADERS)),
            "votes_per_share": (self.utils.pick_header(synonyms.VOTES_PER_SHARE_HEADERS)),
            "weighting": (self.utils.pick_header(synonyms.VOTING_WEIGHTING_HEADERS)),
            # partly paid
            "is_partly_paid": (self.utils.pick_header(synonyms.PARTLY_PAID_HEADERS)),
            "partly_paid_nominal_value_due": (self.utils.pick_header(synonyms.NOMINAL_VALUE_DUE_HEADERS)),
            "partly_paid_premium_due": (self.utils.pick_header(synonyms.PREMIUM_DUE_HEADERS)),
            "whole_premium": (self.utils.pick_header(synonyms.WHOLE_PREMIUM_HEADERS)),
            "call_made_date": (self.utils.pick_header(synonyms.CALL_MADE_DATE_HEADERS)),
            # rights and register
            "rights_description": (self.utils.pick_header(synonyms.RIGHTS_DESCRIPTION_HEADERS)),
            "show_shareholders_on_register": (self.utils.pick_header(synonyms.SHOW_SHAREHOLDERS_ON_REGISTER_HEADERS)),
            "apply_category_numbering": (self.utils.pick_header(synonyms.APPLY_CATEGORY_NUMBERING_HEADERS)),
            "share_class_reference_number": (self.utils.pick_header(synonyms.SHARE_CLASS_REFERENCE_NUMBER_HEADERS)),
            "share_event_label": (self.utils.pick_header(synonyms.SHARE_EVENT_LABEL_HEADERS)),
            # resolution
            "resolution_form": (self.utils.pick_header(synonyms.RESOLUTION_FORM_HEADERS)),
            "meeting_notice_date": (self.utils.pick_header(synonyms.MEETING_NOTICE_DATE_HEADERS)),
            "meeting_date": (self.utils.pick_header(synonyms.MEETING_DATE_HEADERS)),
            "meeting_time": (self.utils.pick_header(synonyms.MEETING_TIME_HEADERS)),
            # notes
            "notes": (self.utils.pick_header(synonyms.SHARE_CLASS_NOTES_HEADERS)),
            "show_notes_on_register": (self.utils.pick_header(synonyms.SHOW_NOTES_ON_REGISTER_HEADERS)),
            # tracking status
            "tracking_status_id": (self.utils.pick_header(synonyms.TRACKING_STATUS_ID_HEADERS)),
            "tracking_assigned_to_id": (self.utils.pick_header(synonyms.ASSIGNED_TO_HEADERS)),
            "tracking_reminder_date": (self.utils.pick_header(synonyms.TRACKING_STATUS_REMINDER_DATE_HEADERS)),
            "tracking_notes": (self.utils.pick_header(synonyms.TRACKING_NOTES_HEADERS)),
            }

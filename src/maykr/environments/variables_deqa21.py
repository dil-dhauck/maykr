#variables.py

COUNTRIES = ["United Kingdom"]

MANAGED_BY_OPTIONS = [
        "David Test New"
        ]

NATIONALITY_OPTIONS = [
    "Afghan", "Albanian", "Algerian", "American", "American Samoa", "Andorran",
    "Angolan", "Anguillan", "Antiguan/Barbudan", "Antillean", "Argentinian",
    "Armenian", "Aruban", "Australian", "Austrian", "Azerbaijani", "Bahamian",
    "Bahraini", "Bangladeshi", "Barbadian", "Belarusian", "Belgian", "Belizean",
    "Beninese", "Bermudan", "Bhutanese", "Bolivian", "Bosnian/Herzegovinian",
    "Botswanan", "Brazilian", "British", "British Virgin Islander", "Bruneian",
    "Bulgarian", "Burkinabe", "Burundian", "Cambodian", "Cameroonian",
    "Canadian", "Cape Verdean", "Caymanian", "Central African", "Chadian",
    "Channel Islander (Guernsey)", "Channel Islander (Jersey)", "Chilean",
    "Chinese", "Chinese (Hong Kong)", "Chinese/Taiwanese", "Christmas Islander",
    "Citizen of Guinea-Bissau", "Cocos Islander", "Colombian", "Comoran",
    "Congolese", "Cook Islander", "Costa Rican", "Croatian", "Cuban",
    "Cypriot", "Czech", "Danish", "Djiboutian", "Dominican", "Dutch",
    "East Timorese", "Ecuadorean", "Egyptian", "Emirian", "English",
    "Equatorial Guinean", "Eritrean", "Estonian", "Ethiopian", "Faeroese",
    "Falkland Islander", "Fijian", "Finnish", "French", "Gabonese", "Gambian",
    "Georgian", "German", "Ghanaian", "Gibraltarian", "Greek", "Greenlandic",
    "Grenadian", "Guadeloupean", "Guamanian", "Guatemalan", "Guianese",
    "Guinean", "Guyanese", "Haitian", "Honduran", "Hungarian", "Icelandic",
    "Indian", "Indonesian", "Iranian", "Iraqi", "Irish", "Israeli", "Italian",
    "Ivorian", "Jamaican", "Japanese", "Jordanian", "Kazakh", "Kenyan",
    "Kiribatian", "Kittitian", "Korean", "Kosovan", "Kuwaiti", "Kyrgyz", "Lao",
    "Latvian", "Lebanese", "Liberian", "Libyan", "Liechtenstein citizen",
    "Lithuanian", "Luxembourgish", "Macanese", "Macedonian", "Madagascan",
    "Mahoran", "Malawian", "Malaysian", "Maldivian", "Malian", "Maltese",
    "Marshallese", "Martinican", "Mauritanian", "Mauritian", "Mexican",
    "Micronesian", "Moldovan", "Monacan", "Mongolian", "Montenegrin",
    "Montserratian", "Moroccan", "Mosotho", "Mozambican", "Myanmarese",
    "Namibian", "Nauruan", "Nepalese", "New Caledonian", "New Zealand",
    "Nicaraguan", "Nigerian", "Nigerien", "Niuean", "North Korean",
    "Northern Irish", "Norwegian", "Omani", "Pakistani", "Palauan",
    "Palestinian", "Panamanian", "Papua New Guinean", "Paraguayan",
    "Peruvian", "Philippine", "Pitcairner", "Polish", "Polynesian",
    "Portuguese", "Puerto Rican", "Qatari", "Reunionese", "Romanian",
    "Russian", "Rwandan", "Sahrawi", "Saint Helenian", "Saint Lucian",
    "Saint Vincentian", "Salvadoran", "Sammarinese", "Samoan", "Sao Tomean",
    "Saudi Arabian", "Scottish", "Senegalese", "Serbian", "Seychellois",
    "Sierra Leonean", "Singaporean", "Slovakian", "Slovenian",
    "Solomon Islander", "Somali", "South African", "South Korean", "Spanish",
    "Sri Lankan", "Stateless", "Sudanese", "Surinamese", "Swazi", "Swedish",
    "Swiss", "Syrian", "Tadjik", "Taiwanese", "Tanzanian", "Thai", "Togolese",
    "Tokelauan", "Tongan", "Trinidadian and Tobagan", "Tristanian", "Tunisian",
    "Turkish", "Turkmen", "Turks and Caicos Islander", "Tuvaluan", "Ugandan",
    "Ukrainian", "United States Minor Outlying Island", "Unknown",
    "Uruguayan", "Uzbek", "Vanuatuan", "Vatican citizen", "Venezuelan",
    "Vietnamese", "Wallisian", "Welsh", "Yemeni", "Yugoslavian", "Zambian",
    "Zimbabwean",
]

DIVISION_PARTNER_OPTIONS = [
    "Systems Software",
    "Application Software",
    "Utilities Software",
    "EMEA Division",
    "Americas Division",
    "Asia-Pacific Division",
]

USER_GROUP_OPTIONS = [
    "Telecommunication",
    "Agriculture",
    "Energy",
    "Computer",
    "Food",
    "Mining",
    "Financial",
    "Chemical",
    "News Media",
    "Transport",
    "Construction",
    "Aerospace",
    "Entertainment",
    "Hospitality",
    "Health Care",
    "Pharmaceutical",
    "Automation Testing",
]

COMPANY_TYPES = [
    "Public Limited Company",
]

COMPANY_STATUSES = [
    "Active",
    "Dormant",
    "Active Non-Trading",
    "Sold",
    "In Liquidation",
    "In Administrative Receivership",
    "In Administration",
    "Liquidated (solvent)",
    "Liquidated (insolvent)",
    "Strike Off Requested",
    "Struck Off",
    "Dissolved",
    "De-registered",
]

SUBCOUNTRIES = [
    "England",
    "England and Wales",
    "Northern Ireland",
    "Scotland",
    "Wales",
]

SECURITY_GROUPS = [ 
    "country code dhauck",
    "Demo Stop (Read)",
    "All Records Not Pending (Standard)",
    "Dave Companies",
    "dhauck security group",
    ]

ADDRESS_TYPES = [
    "Trading At",
    "Registered Office",
    "Presenter",
    "Registered",
    "Alternate Reporting Company",
    ]

#appointment stuff

POSITIONS = [ #AKA Appointment Type
      "dhauck appointment type",
]

APPOINTMENT_GROUPS = [
    "Executive Director",
    "Non-Executive Director",
    "Independent Non-Executive Director",
    "Senior Independent Non-Executive Director",
    "Secretary",
]

APPOINTMENT_STATUSES = [
    "To Retire",
    "To be Rotated/Re-elected",
    "First Elected",
    "Last Elected",
    "Retired",
    "Suspension",
    "Termination of Suspension",
    "For Review",
    "For Review",
]

TRACKING_STATUSES = [ #on UI its called: "Data Library Status/Pending Status". bit confusing init?
    "Pending",
    "Completed",
    "Cancelled",
    "Dead",
    "Awaiting Authorisation",
    "Authorised",
    "Awaiting Signature",
    "Awaiting Filing",
    "Historical",
    "Active",
    "Approved",
    "Due",
    "Overdue",
    "Scheduled",
    "Postponed",
    "Active (Internal Action)",
    "Template",
    "Awaiting Approval",
    "Published",
    "Assigned",
    "Circulated for Approval",
    "Accepted",
    "Rejected",
    "Withdrawn",
    "Draft",
    "Final Draft",
    "Carried Over",
    "InComplete",
    "Awaiting Action",
    "Suspended",
]

USER_NAMES = [
    "David Hauck",
]

#corpo relationships
CORPORATE_RELATIONSHIP_TYPES = [
    "Holding Company",
    "Associated Holding Company",
    "Shareholder",
    "Limited Partner",
    "General Partner",
    "Designated Member",
    "Member",
    "Company",
    "Committee",
    "LLC Member",
    "Corporate Partner/Member",
    "H2C",
    "AH2AS",
    "S2C",
    "LP2LPS",
    "GP2LPS",
    "DM2LLP",
    "M2LLP",
    "C2COMM",
]

CORPORATE_STRUCTURES = [
    "SYSLGLVOTSTR",
    "SYSLGLCAPSTR",
    "SYSPROINTS",
    "SYSVOTINTS",
    "SYSGOVSTR",
    "SYSCONTROL",
    "SYSPARTNERSP",
    "SYSBENEFCRS",
    "SYSFUNDSTR"
]

CONTROL_BY = [
    "Shares",
    "Board",
    "Other"
]

PRIORITY = [
    "High",
    "Medium",
    "Low"
]

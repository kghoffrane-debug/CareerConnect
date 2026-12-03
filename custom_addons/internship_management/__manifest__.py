{
    "name": "Internship Management",
    "version": "19.0.1.0.0",
    "summary": "Manage internship offers, applications, and agreements",
    "category": "Human Resources",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "data/sequence_data.xml",
        "views/internship_offer_views.xml",
        "views/internship_application_views.xml",
        "views/internship_agreement_views.xml",
        "views/internship_menus.xml",
    ],
    "installable": True,
    "application": True,
}

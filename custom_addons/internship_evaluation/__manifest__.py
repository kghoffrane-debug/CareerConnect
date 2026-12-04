{
    "name": "Internship Evaluation",
    "version": "19.0.1.0.0",
    "summary": "Manage and complete internship performance evaluations",
    "category": "Human Resources",
    "license": "LGPL-3",
    "depends": ["base", "internship_management"],
    "data": [
        "security/ir.model.access.csv",
        "data/evaluation_sequence.xml",
        "views/internship_evaluation_views.xml",
    ],
    "installable": True,
    "application": True,
}

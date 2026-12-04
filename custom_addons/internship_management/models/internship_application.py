from odoo import api, fields, models


class InternshipApplication(models.Model):
    _name = "internship.application"
    _description = "Internship Application"
    _order = "application_date desc"

    name = fields.Char(string="Application Reference", required=True)

    candidate_name = fields.Char(
        string="Candidate Name"
    )
    candidate_email = fields.Char(
        string="Candidate Email"
    )

    offer_id = fields.Many2one(
        comodel_name="internship.offer",
        string="Internship Offer",
        required=True,
        ondelete="restrict",
    )

    application_date = fields.Date(
        default=fields.Date.today,
        required=True,
    )

    state = fields.Selection(
        [
            ("new", "New"),
            ("under_review", "Under Review"),
            ("accepted", "Accepted"),
            ("rejected", "Rejected"),
        ],
        default="new",
        required=True,
    )

    cover_letter = fields.Text(string="Cover Letter")
    internal_notes = fields.Text(string="Internal Notes")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("name") or vals["name"] == "/":
                vals["name"] = (
                    self.env["ir.sequence"].next_by_code("internship.application")
                    or "/"
                )
        return super().create(vals_list)


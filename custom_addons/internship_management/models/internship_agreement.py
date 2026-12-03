from odoo import api, fields, models
from odoo.exceptions import ValidationError


class InternshipAgreement(models.Model):
    _name = "internship.agreement"
    _description = "Internship Agreement"
    _order = "create_date desc"

    name = fields.Char(string="Agreement Reference", required=True)
    application_id = fields.Many2one(
        comodel_name="internship.application",
        string="Internship Application",
        required=True,
        ondelete="restrict",
    )
    offer_id = fields.Many2one(
        comodel_name="internship.offer",
        string="Internship Offer",
        required=True,
        ondelete="restrict",
    )
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("sent", "Sent"),
            ("signed", "Signed"),
            ("cancelled", "Cancelled"),
        ],
        default="draft",
        required=True,
    )
    terms = fields.Text(string="Agreement Terms")
    notes = fields.Text(string="Internal Notes")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("name") or vals["name"] == "/":
                vals["name"] = (
                    self.env["ir.sequence"].next_by_code("internship.agreement")
                    or "/"
                )
        return super().create(vals_list)

    @api.constrains("start_date", "end_date")
    def _check_date_range(self):
        for agreement in self:
            if (
                agreement.start_date
                and agreement.end_date
                and agreement.end_date < agreement.start_date
            ):
                raise ValidationError(
                    "The end date must be on or after the start date."
                )

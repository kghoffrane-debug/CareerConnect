from odoo import api, fields, models
from odoo.exceptions import ValidationError


class InternshipOffer(models.Model):
    _name = "internship.offer"
    _description = "Internship Offer"
    _order = "create_date desc"

    name = fields.Char(string="Offer Title", required=True)
    company_name = fields.Char(string="Company", required=True)
    department = fields.Char(string="Department")
    location = fields.Char(string="Location")
    description = fields.Text(string="Description")
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    number_of_positions = fields.Integer(
        string="Number of Positions",
        default=1,
        required=True,
    )
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("published", "Published"),
            ("closed", "Closed"),
        ],
        string="Status",
        default="draft",
        required=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("name") or vals["name"] == "/":
                vals["name"] = (
                    self.env["ir.sequence"].next_by_code("internship.offer") or "/"
                )
        return super().create(vals_list)

    @api.constrains("start_date", "end_date")
    def _check_date_range(self):
        for offer in self:
            if (
                offer.start_date
                and offer.end_date
                and offer.end_date < offer.start_date
            ):
                raise ValidationError(
                    "The end date must be on or after the start date."
                )

    @api.constrains("number_of_positions")
    def _check_number_of_positions(self):
        for offer in self:
            if offer.number_of_positions <= 0:
                raise ValidationError(
                    "The number of positions must be greater than zero."
                )

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class InternshipEvaluation(models.Model):
    _name = "internship.evaluation"
    _description = "Internship Evaluation"
    _order = "evaluation_date desc, id desc"

    name = fields.Char(
        string="Evaluation Reference",
        required=True,
        copy=False,
        readonly=True,
        default="/",
    )
    agreement_id = fields.Many2one(
        comodel_name="internship.agreement",
        string="Internship Agreement",
        required=True,
        ondelete="restrict",
    )
    supervisor_name = fields.Char(
        string="Supervisor",
        required=True,
    )
    evaluation_date = fields.Date(
        string="Evaluation Date",
        required=True,
        default=lambda self: fields.Date.context_today(self),
    )
    technical_score = fields.Float(
        string="Technical Score",
        default=0.0,
    )
    communication_score = fields.Float(
        string="Communication Score",
        default=0.0,
    )
    teamwork_score = fields.Float(
        string="Teamwork Score",
        default=0.0,
    )
    punctuality_score = fields.Float(
        string="Punctuality Score",
        default=0.0,
    )
    overall_score = fields.Float(
        string="Overall Score",
        compute="_compute_overall_score",
        store=True,
        readonly=True,
    )
    strengths = fields.Text(
        string="Strengths",
    )
    improvements = fields.Text(
        string="Areas for Improvement",
    )
    recommendation = fields.Selection(
        [
            ("recommend", "Recommend"),
            ("not_recommend", "Not Recommend"),
        ],
        string="Recommendation",
        required=True,
        default="recommend",
    )
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("completed", "Completed"),
        ],
        string="Status",
        required=True,
        default="draft",
        readonly=True,
        copy=False,
    )

    @api.depends(
        "technical_score",
        "communication_score",
        "teamwork_score",
        "punctuality_score",
    )
    def _compute_overall_score(self):
        for evaluation in self:
            evaluation.overall_score = (
                evaluation.technical_score
                + evaluation.communication_score
                + evaluation.teamwork_score
                + evaluation.punctuality_score
            ) / 4.0

    @api.constrains(
        "technical_score",
        "communication_score",
        "teamwork_score",
        "punctuality_score",
    )
    def _check_scores_range(self):
        score_fields = (
            "technical_score",
            "communication_score",
            "teamwork_score",
            "punctuality_score",
        )
        for evaluation in self:
            for field_name in score_fields:
                score = evaluation[field_name]
                if score < 0.0 or score > 20.0:
                    raise ValidationError(
                        "Each evaluation score must be between 0 and 20."
                    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("name") or vals["name"] == "/":
                vals["name"] = (
                    self.env["ir.sequence"].next_by_code("internship.evaluation")
                    or "/"
                )
        return super().create(vals_list)

    def action_mark_completed(self):
        for evaluation in self:
            missing_fields = []
            if not evaluation.agreement_id:
                missing_fields.append("Internship Agreement")
            if not evaluation.supervisor_name:
                missing_fields.append("Supervisor")
            if not evaluation.evaluation_date:
                missing_fields.append("Evaluation Date")
            if not evaluation.strengths:
                missing_fields.append("Strengths")
            if not evaluation.improvements:
                missing_fields.append("Areas for Improvement")
            if not evaluation.recommendation:
                missing_fields.append("Recommendation")

            if missing_fields:
                raise ValidationError(
                    "The following required information is missing before completion: "
                    + ", ".join(missing_fields)
                    + "."
                )

            evaluation.state = "completed"

    def action_reset_to_draft(self):
        self.write({"state": "draft"})

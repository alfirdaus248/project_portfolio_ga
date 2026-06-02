from odoo import fields, models


class ProjectProject(models.Model):
    _inherit = "project.project"

    ga_strategic_value = fields.Float(string="Strategic Value")
    ga_cost = fields.Float(string="Cost")
    ga_risk = fields.Float(string="Risk")
    ga_duration = fields.Float(string="Duration")
    ga_resource = fields.Float(string="Resource")
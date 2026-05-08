from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    steel_make_id = fields.Many2one(
        'steel.make',
        string='Steel Make'
    )

    thickness = fields.Float()
    width = fields.Float()
    length = fields.Float()

    grade = fields.Char()
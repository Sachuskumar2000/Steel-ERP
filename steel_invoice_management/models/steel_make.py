from odoo import fields, models


class SteelMake(models.Model):
    _name = 'steel.make'
    _description = 'Steel Make'
    _rec_name = 'name'

    name = fields.Char(required=True)

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Make already exists!')
    ]
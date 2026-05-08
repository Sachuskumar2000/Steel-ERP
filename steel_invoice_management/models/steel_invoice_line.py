from odoo import api, fields, models


class SteelInvoiceLine(models.Model):
    _name = 'steel.invoice.line'
    _description = 'Steel Invoice Line'

    invoice_id = fields.Many2one(
        'account.move'
    )

    make_id = fields.Many2one(
        'steel.make',
        string='Make'
    )

    item_id = fields.Many2one(
        'product.product',
        string='Item'
    )

    thickness = fields.Float()
    width = fields.Float()
    length = fields.Float()

    grade = fields.Char()

    qty_nos = fields.Integer()

    qty_mt = fields.Float()

    rate_mt = fields.Float()

    amount = fields.Float(
        compute='_compute_amount',
        store=True
    )

    remark = fields.Char()

    @api.depends('qty_mt', 'rate_mt')
    def _compute_amount(self):
        for rec in self:
            rec.amount = rec.qty_mt * rec.rate_mt

    @api.onchange('make_id')
    def _onchange_make_id(self):
    
        return {
            'domain': {
                'item_id': [
                    ('product_tmpl_id.steel_make_id', '=', self.make_id.id)
                ]
            }
        }

    @api.onchange('item_id')
    def _onchange_item_id(self):

        if self.item_id:

            tmpl = self.item_id.product_tmpl_id

            self.thickness = tmpl.thickness
            self.width = tmpl.width
            self.length = tmpl.length
            self.grade = tmpl.grade
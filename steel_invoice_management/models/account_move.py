from odoo import fields, models
from odoo.exceptions import ValidationError


class AccountMove(models.Model):
    _inherit = 'account.move'

    steel_line_ids = fields.One2many(
        'steel.invoice.line',
        'invoice_id',
        string='Steel Items'
    )

    def action_post(self):

        for move in self:

            invoice_lines = []

            for line in move.steel_line_ids:

                invoice_lines.append((0, 0, {

                    'product_id': line.item_id.id,

                    'name': (
                        f"{line.item_id.name} "
                        f"{line.thickness}x"
                        f"{line.width}x"
                        f"{line.length}"
                    ),

                    'quantity': line.qty_mt,

                    'price_unit': line.rate_mt,
                }))

            move.invoice_line_ids = [(5, 0, 0)] + invoice_lines

        res = super().action_post()

        for move in self:

            if move.move_type != 'out_invoice':
                continue

            picking_type = self.env.ref(
                'stock.picking_type_out'
            )

            customer_location = self.env.ref(
                'stock.stock_location_customers'
            )

            stock_location = (
                picking_type.default_location_src_id
            )

            
            picking = self.env['stock.picking'].with_context(
            default_move_type=False).create({

                'partner_id': move.partner_id.id,

                'picking_type_id': picking_type.id,

                'location_id': stock_location.id,

                'location_dest_id': customer_location.id,

                'origin': move.name,
                
                'move_type': 'direct',
            })


            for line in move.steel_line_ids:
                if line.item_id.qty_available < line.qty_mt:

                    raise ValidationError(
            
                        f"Not enough stock for "
                        f"{line.item_id.name}\n\n"
            
                        f"Available Quantity : "
                        f"{line.item_id.qty_available}\n"
            
                        f"Required Quantity : "
                        f"{line.qty_mt}"
                    )

                self.env['stock.move'].create({

                    'name': line.item_id.name,

                    'product_id': line.item_id.id,

                    'product_uom_qty': line.qty_mt,

                    'product_uom': line.item_id.uom_id.id,

                    'picking_id': picking.id,

                    'location_id': stock_location.id,

                    'location_dest_id': customer_location.id,
                })

       

            picking.action_confirm()

     

            picking.action_assign()


            for stock_move in picking.move_ids_without_package:

                stock_move.quantity_done = (
                    stock_move.product_uom_qty
                )

  
            picking.button_validate()

        return res
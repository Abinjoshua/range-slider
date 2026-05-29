# -*- coding: utf-8 -*-
from odoo import fields, models, Command


class ProductProduct(models.Model):
    _inherit = 'product.product'

    quality_level = fields.Integer('Quality Level')

    def create_purchase_order(self):
        print(self.variant_seller_ids.id)
        """ Function to add a button, which when clicked creates a purchase order and automatically receives it and updates the quantity on hand"""
        self.env['purchase.order'].create({
            'partner_id': self.variant_seller_ids.id,
            'state':'purchase',
            'order_line': [
                Command.create({
                    'product_id': self.id,
                    'product_qty': self.quality_level,
                    'price_unit': self.standard_price,
                })],
        })
        current_po = self.purchase_order_line_ids
        current_receipt = current_po[0].order_id.picking_ids
        current_receipt.button_validate()



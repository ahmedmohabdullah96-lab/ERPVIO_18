# -*- coding: utf-8 -*-
from odoo import api, fields, models


class NexaFashionOrder(models.Model):
    _name = 'nexa.fashion.order'
    _description = 'NEXA Fashion Floor Order Ticket'
    _order = 'id desc'

    name = fields.Char(string='Ticket #', required=True, copy=False, readonly=True, default='New', index=True)
    customer_name = fields.Char(string='Customer Name', default='Walk-in Customer')
    customer_phone = fields.Char(string='Phone')
    salesperson_id = fields.Many2one('res.users', string='Sales Associate', default=lambda self: self.env.user)
    cashier_id = fields.Many2one('res.users', string='Cashier')
    state = fields.Selection(
        [
            ('waiting', 'Waiting Payment'),
            ('paid', 'Paid'),
            ('cancel', 'Cancelled'),
        ],
        string='Status',
        default='waiting',
        index=True,
    )
    payment_method = fields.Selection(
        [
            ('cash', 'Cash'),
            ('card', 'Card'),
            ('instapay', 'Instapay'),
        ],
        string='Payment Method',
    )
    amount_tendered = fields.Float(string='Amount Tendered', digits=(12, 2))
    amount_change = fields.Float(string='Change', digits=(12, 2))
    line_ids = fields.One2many('nexa.fashion.order.line', 'order_id', string='Items')
    amount_untaxed = fields.Float(string='Subtotal', compute='_compute_totals', store=True, digits=(12, 2))
    amount_tax = fields.Float(string='VAT 14%', compute='_compute_totals', store=True, digits=(12, 2))
    amount_total = fields.Float(string='Total', compute='_compute_totals', store=True, digits=(12, 2))
    paid_at = fields.Datetime(string='Paid At')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name') or vals['name'] == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('nexa.fashion.order') or '1001'
        return super().create(vals_list)

    @api.depends('line_ids.price_subtotal')
    def _compute_totals(self):
        for rec in self:
            sub = sum(rec.line_ids.mapped('price_subtotal'))
            tax = round(sub * 0.14, 2)
            rec.amount_untaxed = round(sub, 2)
            rec.amount_tax = tax
            rec.amount_total = round(sub + tax, 2)


class NexaFashionOrderLine(models.Model):
    _name = 'nexa.fashion.order.line'
    _description = 'NEXA Fashion Floor Order Line'

    order_id = fields.Many2one('nexa.fashion.order', string='Order', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product', required=True)
    product_name = fields.Char(string='Product Name', required=True)
    barcode = fields.Char(string='Barcode')
    qty = fields.Integer(string='Qty', default=1, required=True)
    price_unit = fields.Float(string='Unit Price', digits=(12, 2), required=True)
    price_subtotal = fields.Float(string='Subtotal', compute='_compute_subtotal', store=True, digits=(12, 2))

    @api.depends('qty', 'price_unit')
    def _compute_subtotal(self):
        for line in self:
            line.price_subtotal = round((line.qty or 0) * (line.price_unit or 0.0), 2)

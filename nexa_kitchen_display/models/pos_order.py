# -*- coding: utf-8 -*-
from odoo import fields, models


class PosOrder(models.Model):
    _inherit = 'pos.order'

    kitchen_state = fields.Selection(
        [
            ('new', 'New'),
            ('preparing', 'Preparing'),
            ('ready', 'Ready'),
            ('done', 'Served'),
        ],
        string='Kitchen Status',
        default='new',
        copy=False,
        index=True,
    )

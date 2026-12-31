# -*- coding: utf-8 -*-
from odoo import models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    def _action_to_open_ui(self):
        self.ensure_one()
        # Allow opening native Odoo POS UI explicitly via context if needed
        if self.env.context.get('nexa_native_ui'):
            return super()._action_to_open_ui()
        return {
            'type': 'ir.actions.act_url',
            'url': f'/nexa/pos?config_id={self.id}',
            'target': 'self',
        }

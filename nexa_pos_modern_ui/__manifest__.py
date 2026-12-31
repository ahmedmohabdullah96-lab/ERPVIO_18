# -*- coding: utf-8 -*-
{
    'name': 'NEXA Modern POS Cashier UI (4 Themes)',
    'version': '18.0.2.0.0',
    'category': 'Point of Sale',
    'summary': '4 switchable Odoo 18 POS themes: Premium Dark Mode, Arabic RTL Fast Service, Restaurant Floor Mode, and Minimalist iOS Style',
    'author': 'NEXA Retail Group',
    'depends': ['point_of_sale'],
    'assets': {
        'point_of_sale._assets_pos': [
            'nexa_pos_modern_ui/static/src/css/nexa_pos_ui.css',
            'nexa_pos_modern_ui/static/src/js/theme_switcher.js',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}

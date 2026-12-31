# -*- coding: utf-8 -*-
{
    'name': 'NEXA FreshPOS — Modern All-in-One POS Screen',
    'version': '18.0.2.0.0',
    'category': 'Point of Sale',
    'summary': 'Sets the modern FreshPOS split-screen UI (/nexa/pos?config_id=X) as the default screen when opening ANY Odoo 18 POS session',
    'author': 'NEXA Retail Group',
    'depends': ['point_of_sale', 'product'],
    'data': [
        'views/modern_pos_menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}

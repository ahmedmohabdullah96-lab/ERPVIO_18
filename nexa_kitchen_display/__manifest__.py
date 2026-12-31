# -*- coding: utf-8 -*-
{
    'name': 'NEXA Kitchen Display System (KDS)',
    'version': '18.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Live dual-screen Kitchen Display System (/nexa/kitchen) synced with Odoo 18 POS Restaurant orders',
    'author': 'NEXA Retail Group',
    'depends': ['point_of_sale', 'pos_restaurant'],
    'data': [
        'views/kitchen_menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}

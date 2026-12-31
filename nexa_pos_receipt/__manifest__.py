# -*- coding: utf-8 -*-
{
    'name': 'NEXA POS Receipt Design',
    'version': '18.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Modern structured & branded 80mm thermal receipt design for NEXA Retail Group POS',
    'author': 'NEXA Retail Group',
    'depends': ['point_of_sale'],
    'assets': {
        'point_of_sale._assets_pos': [
            'nexa_pos_receipt/static/src/css/nexa_pos_receipt.css',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}

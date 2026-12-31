# -*- coding: utf-8 -*-
{
    'name': 'NEXA Fashion Order & Cashier Queue',
    'version': '18.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Dual-screen clothing store workflow: barcode order entry (/nexa/fashion/order) + cashier payment by ticket number (/nexa/fashion/cashier)',
    'author': 'NEXA Retail Group',
    'depends': ['point_of_sale', 'product'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/fashion_menu.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}

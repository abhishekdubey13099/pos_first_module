{
    'name': 'Jai Shree Ram',
    'version': '1.0',
    'author': 'Ram Bhakt',
    'description': 'A simple app to spread the message of Jai Shree Ram',
    'category': 'Point of Sale',
    'summary': 'A POS app dedicated to the message of Jai Shree Ram',
    'depends': ['point_of_sale'],  
    # 'data': [
        # 'views/pos_order_views.xml',
        # 'views/pos_config_views.xml',
        # 'views/pos_templates.xml',
    # ],  
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_first_module/static/**/*',
        ],
    },
    # 'price': 101,
    # 'currency': 'USD',
    'license': 'LGPL-3',
}
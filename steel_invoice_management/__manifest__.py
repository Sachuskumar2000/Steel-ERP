{
    'name': 'Steel Invoice Management',
    'version': '16.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Steel Invoice Entry with Dimensions',
    'depends': [
        'account',
        'stock',
        'sale_management',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/steel_make_data.xml',
        'data/product_data.xml',
        'views/steel_menu.xml',     
        'views/steel_make_views.xml',
        'views/product_views.xml',    
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
}
{
    'name': 'Sale Invoice Delivery Rule',
    'version': '1.0',
    'summary': 'Restrict invoicing based on delivery status',
    'description': """
    Prevent wrong invoicing when delivery is incomplete.
    """,
    'category': 'Sales',
    'depends': ['sale', 'stock', 'account'],
    'data': [
        'views/sale_order_view.xml',
    ],
    'installable': True,
    'application': True,
}
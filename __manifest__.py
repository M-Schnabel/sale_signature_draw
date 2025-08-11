{
    'name': 'Sales Signature with Drawing',
    'version': '1.0',
    'depends': ['sale', 'web_digital_sign', 'mail'],
    'author': 'Martí Schnabel',
    'category': 'Sales',
    'summary': 'Enable drawing signature on sales orders',
    'data': [
        'views/sale_signature_view.xml',
    ],
    'installable': True,
    'application': False,
}

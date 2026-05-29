# -*- coding: utf-8 -*-
{
    'name': 'Slider widget',
    'version': '19.0.1.0.0',
    'license': "LGPL-3",
    'summary': 'Module to add slider widget',
    'author': "Cybrosys",
    'website': "http://www.cybrosys.com",
    'depends': ['base', 'product'],
    'sequence': 1,
    'application': True,
    'installable': True,
    'auto_install': True,
    'data': [
        'views/product_product_views.xml'
    ],
    'assets': {
        'web.assets_backend': ['range_slider/static/src/xml/range_slider.xml',
                               'range_slider/static/src/js/range_slider.js', ],
    },
}

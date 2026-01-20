# -*- coding: utf-8 -*-
{
    'name': 'Certificate Management System',
    'summary': """The ability to provide certificates to users, vendors, employees, and customers will be added to this module. Keep track of the certificate allocation history.""",
    'description': """
        The ability to provide certificates to users, vendors, employees, and customers will be added to this module. Keep track of the certificate allocation history.
        Certification User Certification Employee Certification Employee Certificate Product Warranty Certificate
    """,
    'version': '1.0.1',
    'category': 'Extra Addons',
    'author': "Smarten Technologies Pvt. Ltd.",
    'support': 'info@smarten.com.np',
    'website': 'https://www.smarten.com.np',
    'license': 'OPL-1',
    'depends': ["mail", "digest"],
    'data' : [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/data.xml',
        'data/digest_data.xml',
        'views/certificate_management_view.xml',
        'views/digest_view.xml',
        'report/certificate_report.xml',
        'views/menu_item.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'images': [
        'static/description/acs_certificate_almightycs_cover.jpg',
    ],
    'installable': True,
    'application': True,
    'sequence': 1,
    'price': 35,
    'currency': 'USD',
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
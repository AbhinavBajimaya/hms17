# -*- coding: utf-8 -*-
{
    'name': 'Electronic Consent Form',
    'summary': """Employee and customer electronic consent forms.""",
    'description': """
        Employee and customer electronic consent forms.
    """,
    'version': '1.0.1',
    'category': 'Extra Addons',
    'author': 'Smarten Technologies Pvt. Ltd.',
    'support': 'info@smarten.com.np',
    'website': 'https://www.smarten.com.np',
    'license': 'OPL-1',
    'depends': ["mail","portal"],
    'data' : [
        'security/security.xml',
        'security/ir.model.access.csv',
        'report/consent_document_report.xml',
        'data/data.xml',
        'data/mail_template.xml',
        'views/consent_form_view.xml',
        'views/portal_template.xml',
        'views/menu_item.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'images': [
        'static/description/odoo_acs_consent_form_almightycs.jpg',
    ],
    'installable': True,
    'application': True,
    'sequence': 1,
    'price': 66,
    'currency': 'USD',
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
# -*- coding: utf-8 -*-
{
    'name': 'Partner Incentive / Commission Management',
    'category': 'Accouting',
    'summary': 'Choice to pay commission and fees to system contacts for customers, referrals, employees, and third parties',
    'description': """
        Incentive for Employees Incentive Management
        application to manage user commission for different objects. AlmightyCS
    """,
    'version': '1.0.1',
    'author': 'Smarten Technologies Pvt. Ltd.',
    'support': 'info@smarten.com',
    'website': 'https://www.smarten.com.np',
    'license': 'OPL-1',
    'depends': ['account'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/data.xml',
        'wizard/create_commission_bill_views.xml',
        'reports/commission_sheet_report.xml',
        'views/commission_view.xml',
        'views/commission_sheet_view.xml',
        'views/partner_view.xml',
        'views/res_config_settings_views.xml',
        'views/account_view.xml',
        'views/menu_item.xml',
    ],
    'images': [
        'static/description/acs_commission_almightycs_cover.jpg',
    ],
    'installable': True,
    'application': True,
    'sequence': 1,
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
# -*- coding: utf-8 -*-
{
    'name': "KTG Management Application",
    'summary': "KTG Management Application",
    'description': "KTG Management Application",
    'author': "KTG",
    'sequence': 1,
    'category': 'Other',
    'version': '14.0.1.0.0',
    'depends': ['web', 'mail'],
    'license': "LGPL-3",
    # always loaded
    'data': [
        'security/ktg_security.xml',
        'security/ir.model.access.csv',
        'data/generating_ktg_member_number.xml',
        'views/member_view.xml',
        'views/financial_year_view.xml',
        'views/drive_setup_view.xml',
        'views/drive_participation_view.xml',
        'views/annual_subscription.xml',
        'report/report_menu.xml',
        'report/member_report.xml',
        'wizard/ktg_member_report_wizard.xml',
        'menu/ktg_menu.xml',
    ],
    'installable': True,
    'application': True,
}

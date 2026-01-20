# -*- coding: utf-8 -*-
{
    'name': 'Clinic - Hospital Management System',
    'summary': 'Hospital management system for controlling the flow of hospitals and other healthcare facilities',
    'description': """
        A hospital's management system for overseeing the flow of medical facilities and hospitals
        Health Care Flows Manage Clinic using ACS HMS Clinic Management

        This module assists you in managing your clinics and hospitals, including patient and physician information, prescriptions, treatments, doctor appointments, and patient invoices. Additionally, you can specify a patient's medical alerts and obtain information on appointments, treatments, and prescriptions. It has every fundamental element needed in the health care sector.
        
        medical services administration of healthcare management of healthcare Department of Health 
        Information system for hospital management hospital administration Odoo medical alert system (HMS)""",
    'version': '1.0.4',
    'category': 'Medical',
    'author': 'Smarten Technologies Pvt. Ltd.',
    'support': 'info@smarten.com.np',
    'website': 'https://www.smarten.com.np',
    'license': 'OPL-1',
    'depends': ['acs_hms_base', 'web_timer_widget', 'website', 'digest'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',

        'report/patient_cardreport.xml',
        'report/report_medical_advice.xml',
        'report/report_prescription.xml',
        'report/appointment_report.xml',
        'report/evaluation_report.xml',
        'report/treatment_report.xml',
        'report/procedure_report.xml',
        'report/medicines_label_report.xml',

        'data/sequence.xml',
        'data/mail_template.xml',
        'data/hms_data.xml',
        'data/digest_data.xml',
        
        'wizard/cancel_reason_view.xml',
        'wizard/pain_level_view.xml',
        'wizard/reschedule_appointments_view.xml',

        'views/hms_base_views.xml',
        'views/patient_view.xml',
        'views/physician_view.xml',
        'views/evaluation_view.xml',
        'views/appointment_view.xml',
        'views/diseases_view.xml',
        'views/medicament_view.xml',
        'views/prescription_view.xml',
        'views/medication_view.xml',
        'views/treatment_view.xml',
        'views/procedure_view.xml',
        'views/resource_cal.xml',
        'views/medical_alert.xml',
        'views/account_view.xml',
        'views/product_kit_view.xml',
        'views/template.xml',
        'views/res_config_settings_views.xml',
        'views/digest_view.xml',
        'views/res_users.xml',
        'views/menu_item.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'acs_hms/static/src/js/hms_graph_field.js',
            'acs_hms/static/src/js/hms_graph_field.xml',
            'acs_hms/static/src/js/hms_graph_field.scss',
            'acs_hms/static/src/scss/custom.scss',
        ]
    },
    'demo': [
        'demo/doctor_demo.xml',
        'demo/patient_demo.xml',
        'demo/appointment_demo.xml',
        'demo/medicament_demo.xml',
    ],
    'images': [
        'static/description/hms_almightycs_cover.gif',
    ],
    'installable': True,
    'application': True,
    'sequence': 1,
    'price': 36,
    'currency': 'USD',
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
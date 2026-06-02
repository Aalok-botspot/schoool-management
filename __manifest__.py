{
    'name': "school_management",
    'summary': "School Management System",

    'description': """
        School Management Module for managing students, teachers and classes.
    """,

    'author': "Botspot",
    'website': "https://www.yourcompany.com",

    'category': 'Education',
    'version': '0.1',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/student_form_view.xml',
        'views/teacher_form_view.xml',
        'views/school_form_view.xml',
        'views/menuitem.xml'
    ],

    'installable': True,
    'application': True,
}
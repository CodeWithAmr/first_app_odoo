{
    'name': "Todo Management",
    'version': '1.0',
    'author': "Amr Al-maamari",
    'category': '',

    'depends': [
        'base','contacts','mail',
    ],
    'data': [
        # سيتم إضافة ملفات الـ XML هنا لاحقاً
        'security/ir.model.access.csv',
        'views/base_menu.xml',
        'views/todo_task_view.xml',
    ],

    'application': True,
}
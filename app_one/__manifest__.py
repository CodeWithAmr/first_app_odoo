{
    'name': "App One",
    'version': '1.0',
    'author': "Amr Al-maamari",
    'category': '',

    'depends': [
        'base','sale_management','mail',
    ],
    'data': [
        # سيتم إضافة ملفات الـ XML هنا لاحقاً
        'security/ir.model.access.csv',
         'views/sale_order_view.xml',
        'views/base_menu.xml',
        'views/estate_property_view.xml',
        'views/owner_view.xml',
        'views/tag_view.xml',

    ],
'assets': {
    'web.assets_backend': [
        'app_one/static/src/css/owner.css',
    ],
},
    'application': True,
}
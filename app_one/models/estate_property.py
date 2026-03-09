from odoo import models, fields, api
from odoo.exceptions import ValidationError


class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Estate Property Table'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=True)
    description = fields.Text(required=True)
    postcode = fields.Char(tracking=True)
    expected_price = fields.Float()
    selling_price = fields.Float(tracking=True)
    total_price = fields.Float(
        compute='_compute_total_price',
        store=True,
        string="Total Price"
    )
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West')
    ], default='north')

    owner_id= fields.Many2one('owner')
    room_ids = fields.One2many('room','estate_property_id')


    @api.constrains('expected_price')
    def _check_expected_price_not_null(self):
        for record in self:
            if record.expected_price <= 0:
                raise ValidationError('السعر المتوقع يجب أن يكون أكبر من صفر!')

    # Python   Inheritance
    @api.model_create_multi
    def create(self, vals_list):
        res =super(EstateProperty,self).create(vals_list)
        print("------- SUCCESS: Entered _create method -------")
        return res

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, **kwargs):
        # طباعة للتأكد من أن السيرفر دخل الدالة
        print("------- SUCCESS: Entered _search method -------")
        # استدعاء الدالة الأصلية مع تمرير المعاملات الأساسية والوسائط الإضافية
        res = super()._search(domain, offset=offset, limit=limit, order=order, **kwargs)
        return res

    def write(self, vals):
        res=super(EstateProperty,self).write(vals)
        print("------- SUCCESS: Entered _write method -------")
        return res

    def unlink(self):
        res=super(EstateProperty,self).unlink()
        print("------- SUCCESS: Entered _unlink method -------")
        return res

    @api.depends('selling_price', 'expected_price')
    def _compute_total_price(self):
        for record in self:
            record.total_price = record.selling_price - record.expected_price

    # this for ui change only
    @api.onchange('name')
    def onchange_name(self):
        for record in self:
            if not record.name:
                return {
                    'warning': {
                        'title': "Warning",
                        'message': "Name cannot be empty"
                    }
                }


from odoo import models, fields

class SaleOrderInherit(models.Model):
    _inherit = "sale.order"
    custom_note = fields.Char(string="Custom Note")
    age = fields.Integer(string="Age")

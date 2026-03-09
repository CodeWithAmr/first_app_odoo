from odoo import fields,models,api
class Room(models.Model):
    _name = 'room'
    name = fields.Char(string="Room Name")
    number = fields.Char(string="Room Number")
    estate_property_id = fields.Many2one('estate.property', string="Property")


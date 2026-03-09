from odoo import models,fields
class Owner(models.Model):
    _name = 'owner'
    name=fields.Char(string="Name",required=True)
    age = fields.Integer(string="Age",required=True)
    estate_property_ids=fields.One2many("estate.property","owner_id")
    tag_ids=fields.Many2many("tag")
    state=fields.Selection([('draft', 'Draft'),
    ('confirmed', 'Confirmed'),
    ('sold', 'Sold'),
    ('canceled', 'Canceled'),],
    string="Status",default='draft')
    estate_bedrooms= fields.Integer(related="estate_property_ids.bedrooms",string="Bedrooms",readonly=False)


    def action_sold(self):
        for record in self:
            record.state = 'sold'

    def action_canceled(self):
        for record in self:
            record.state = 'canceled'

    # make more action and work_flow
    # example if it is canclled he can't do any thing '
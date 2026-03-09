from odoo import models,fields,api
class Tag(models.Model):
    _name='tag'
    name=fields.Char(string="Name",required=True)
    owner_ids=fields.Many2many("owner")

    @api.model_create_multi
    def create(self, vals_list):
        res =super(Tag,self).create(vals_list)
        print("------- SUCCESS: Entered _create from TAG method -------")
        return res
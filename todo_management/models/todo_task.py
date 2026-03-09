from  odoo  import fields, models, api

class TodoTask(models.Model):
    _name = 'todo.task'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    name = fields.Char(required=True,tracking=True)
    assignee_id = fields.Many2one('res.partner',string="Assgin To", required=True)
    description = fields.Char(string="Description")
    due_date = fields.Date(string="Due Date",tracking=True)
    state = fields.Selection([('new',"New"),('in_progress',"In Progress"),('completed',"Completed")],string="Status",default='new')
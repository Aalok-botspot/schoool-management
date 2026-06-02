from odoo import models, fields, api


class School(models.Model):
    _name = 'school.schools'
    _description = 'School Table'

    name = fields.Char(string="School Name")
    owner_Name = fields.Char(string="Owner Name")
    email = fields.Char(string="Email")
    contact_Number=fields.Char(string="Contact Number")
    address = fields.Text(string=" School Address")

    schools_id=fields.Many2many('school.teacher','school_teacher_rel','teacher_id','school_id',string='Teachers')

from odoo import models, fields, api


class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher table'
      
    name = fields.Char(string="Teacher Name")
    first_Name = fields.Char(string="First Name")
    last_Name = fields.Char(string="Last Name")
    age = fields.Integer(string="Age")
    subject = fields.Char(string="Subject")
    email = fields.Char(string="Email")
    mobile_Number = fields.Char(string="Mobile Number")
    subject_Description = fields.Text(string="Subject Description")


    teachers_id=fields.Many2many('school.schools','school_teacher_rel','school_id','teacher_id',string="Schools")
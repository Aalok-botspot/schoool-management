from odoo import models, fields, api


class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher table'
      
    name = fields.Char(string="name")
    f_name = fields.Char(string="f_name")
    l_name = fields.Char(string="l_name")
    age = fields.Integer(string="age")
    subject = fields.Char(string="subject")
    email = fields.Char(string="email")
    m_number = fields.Char(string="mobile number")
    subject_desc = fields.Text(string="subject description")
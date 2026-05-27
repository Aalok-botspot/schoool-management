from odoo import models, fields, api


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student Table'

    name = fields.Char(string="student name")
    f_name=fields.Char(string="father name")
    l_name=fields.Char(string="last name")
    age = fields.Integer(string="age")
    email = fields.Char(string="Email")
    m_number=fields.Char(string="Mobile number")
    description = fields.Text(string="add description")
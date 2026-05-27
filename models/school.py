from odoo import models, fields, api


class School(models.Model):
    _name = 'school.schools'
    _description = 'School Table'

    s_name = fields.Char(string="school name")
    owner_name = fields.Char(string="owner name")
    email = fields.Char(string="email")
    c_number=fields.Char(string="contact number")
    address = fields.Text(string=" school address")
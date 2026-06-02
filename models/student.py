from odoo import models, fields, api


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student Table'

    name = fields.Char(string="Student Name")
    father_Name=fields.Char(string="Father Name")
    last_Name=fields.Char(string="Last Name")
    email = fields.Char(string="Email")
    mobile_Number=fields.Char(string="Mobile Number")
    description = fields.Text(string="Add Description")
    total_Fees=fields.Float(string="Total Fees")
    paid_Fees=fields.Float(string="Paid Fees")
    remaining_Fees=fields.Float(
        string="Remaining Fees",
        compute="compute_remaining_fees",
        # store=True
    )

    @api.depends('total_Fees','paid_Fees')
    def compute_remaining_fees(self):
        for rec in self:
            rec.remaining_Fees=rec.total_Fees-rec.paid_Fees
    
    age=fields.Integer(string="Age")
    age_Status=fields.Char(string="age_Status")

    @api.onchange('age')
    def _onchange_age(self):
        for rec in self:
            if(rec.age and rec.age<18):
                rec.age_Status="Minor"
            else:
                rec.age_Status="Adult"

    state = fields.Selection([
    ('draft', 'Draft'),
    ('admitted', 'Admitted'),
    ('passed', 'Passed'),
    ('failed', 'Failed')
    ], string="State", default='draft')


    def action_admit(self):
        for rec in self:
            rec.state = "admitted"

    def action_pass(self):
        for rec in self:
            rec.state = "passed"

    def action_fail(self):
        for rec in self:
            rec.state = "failed"

    student_id=fields.Many2one('school.teacher',string="student id")


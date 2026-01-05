from odoo import models, fields


class SaleOrderInherit(models.Model):
    _inherit = "sale.order"

    contact_number = fields.Char(string="Contact Number")

    customer_email = fields.Char(string="Customer Email")

    customer_phone = fields.Char(string="Customer Phone")

    order_Date = fields.Datetime(string="Order Date")

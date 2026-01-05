from odoo import models, fields


class HotelFloor(models.Model):

    _name = "hotel.floor"  # table name in the database
    _description = "Hotel Floor Management"

    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Floor Name", required=True, tracking=True)
    # manager_name = fields.Char(string="Manager Name")

    hotel_manager_name = fields.Many2one("hr.employee", string="Floor Manager")

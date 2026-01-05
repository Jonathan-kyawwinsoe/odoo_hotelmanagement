from odoo import models, fields


class HotelRoom(models.Model):

    _name = "hotel.room"  # table name in the database
    _description = "Hotel Room Management"

    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Room Name", required=True, tracking=True)

    floor_name_hotel = fields.Many2one("hotel.floor")

    Amenity = fields.Many2many("hotel.amenity")

from odoo import models, fields


class HotelAmenity(models.Model):

    _name = "hotel.amenity"  # table name in the database
    _description = "Hotel Amenity Management"

    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string="Amenity Name")

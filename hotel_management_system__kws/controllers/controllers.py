# -*- coding: utf-8 -*-
# from odoo import http


# class HotelManagementSystemKws(http.Controller):
#     @http.route('/hotel_management_system__kws/hotel_management_system__kws', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/hotel_management_system__kws/hotel_management_system__kws/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('hotel_management_system__kws.listing', {
#             'root': '/hotel_management_system__kws/hotel_management_system__kws',
#             'objects': http.request.env['hotel_management_system__kws.hotel_management_system__kws'].search([]),
#         })

#     @http.route('/hotel_management_system__kws/hotel_management_system__kws/objects/<model("hotel_management_system__kws.hotel_management_system__kws"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('hotel_management_system__kws.object', {
#             'object': obj
#         })


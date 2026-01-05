# -*- coding: utf-8 -*-
# from odoo import http


# class SaleOrderCustomization(http.Controller):
#     @http.route('/sale_order_customization/sale_order_customization', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sale_order_customization/sale_order_customization/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sale_order_customization.listing', {
#             'root': '/sale_order_customization/sale_order_customization',
#             'objects': http.request.env['sale_order_customization.sale_order_customization'].search([]),
#         })

#     @http.route('/sale_order_customization/sale_order_customization/objects/<model("sale_order_customization.sale_order_customization"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sale_order_customization.object', {
#             'object': obj
#         })


from odoo import fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    delivery_time = fields.Char(string="Tiempo de Entrega/Stock")

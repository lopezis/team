from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    quote_customer_title = fields.Char(
        string='Título del cliente',
        default='Cliente',
        help='Título que se muestra antes de los datos del cliente en el PDF.',
    )
    quote_salesperson_label = fields.Char(
        string='Etiqueta del vendedor',
        default='Ejecutivo',
        help='Etiqueta que reemplaza a "Vendedor" en el PDF.',
    )

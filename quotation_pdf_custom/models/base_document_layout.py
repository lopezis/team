from odoo import fields, models


class BaseDocumentLayout(models.TransientModel):
    _inherit = 'base.document.layout'

    quote_customer_title = fields.Char(
        related='company_id.quote_customer_title',
        readonly=False,
    )
    quote_salesperson_label = fields.Char(
        related='company_id.quote_salesperson_label',
        readonly=False,
    )

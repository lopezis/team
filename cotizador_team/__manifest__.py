{
    "name": "Cotizador Team",
    "version": "18.0.1.0.0",
    "category": "Sales",
    "summary": "Personaliza el PDF de la cotización: cantidad sin unidades, sin subtotal por sección y columna Stock.",
    "author": "Isaac Lopez",
    "license": "AGPL-3",
    "depends": ["sale"],
    "data": [
        "views/sale_order_line_views.xml",
        "report/sale_order_report.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}

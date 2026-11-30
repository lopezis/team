{
    'name': 'Quotation PDF Custom',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Personaliza el PDF de cotizacion con textos configurables',
    'description': """
Personaliza la plantilla del PDF de cotizacion/pedido de venta.

Permite configurar desde Ajustes > Empresas > Configurar el diseño del
documento:
- El titulo que se muestra antes de los datos del cliente.
- La etiqueta del vendedor (por defecto "Ejecutivo" en lugar de "Vendedor").

Ademas reduce el tamano del numero de cotizacion en el encabezado.
    """,
    'author': '1992ing',
    'license': 'LGPL-3',
    'depends': ['sale'],
    'data': [
        'views/base_document_layout_views.xml',
        'views/report_saleorder.xml',
    ],
    'assets': {
        'web.report_assets_common': [
            'quotation_pdf_custom/static/src/scss/report.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}

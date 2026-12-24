# -*- coding: utf-8 -*-
{
    "name": "Odoo Checkout Fields | Show, Hide, Require & Rename Shop Address Fields",
    "version": "18.0.1.0.0",
    "summary": "Tailor the Odoo checkout address form per website: hide unneeded fields, make others required and rename labels, with a server-side check.",
    "author": "ModForge",
    "images": ["static/description/cover.png",
               "static/description/screenshot_1.png",
               "static/description/screenshot_2.png"],
    "license": "OPL-1",
    "category": "Website/Website",
    "depends": ["website_sale"],
    "data": [
        "security/ir.model.access.csv",
        "views/website_views.xml",
        "views/templates.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
    "application": False,
    "price": 29.0,
    "currency": "USD",
}

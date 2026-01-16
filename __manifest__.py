{
    "name": "Real Estate Website & CRM",
    "version": "1.0",
    "category": "Real Estate",
    "summary": "Real Estate Website with CRM Lead Management",
    "depends": ["base", "crm", "website"],
    "data": [
        "security/ir.model.access.csv",

        "views/property_views.xml",
        "views/property_type_views.xml",
        "views/property_location_views.xml",
        "views/crm_lead_views.xml",

        "views_website/website_menu.xml",
        "views_website/property_list_template.xml",
        "views_website/property_detail_template.xml",
        "views_website/property_contact_template.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "real_estate_crm/static/src/css/style.css",
        ],
    },
    "installable": True,
    "application": True,
}

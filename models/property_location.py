from odoo import models, fields

class PropertyLocation(models.Model):
    _name = "property.location"
    _description = "Property Location"

    name = fields.Char(required=True)

from odoo import models, fields

class PropertyImage(models.Model):
    _name = "real.estate.property.image"
    _description = "Property Images"

    name = fields.Char(string="Image Name")
    image = fields.Binary(string="Image", required=True)
    property_id = fields.Many2one(
        "real.estate.property",
        string="Property",
        ondelete="cascade"
    )

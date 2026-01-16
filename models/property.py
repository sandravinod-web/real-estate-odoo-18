from odoo import models, fields

class RealEstateProperty(models.Model):
    _name = "real.estate.property"
    _description = "Real Estate Property"

    name = fields.Char(required=True)
    price = fields.Float(required=True)
    location_id = fields.Many2one("property.location", string="Location")
    type_id = fields.Many2one("property.type", string="Property Type")
    agent_id = fields.Many2one("res.users", string="Agent")
    description = fields.Text()
    # image = fields.Binary()
    image_ids = fields.One2many(
        "real.estate.property.image",
        "property_id",
        string="Gallery Images"
    )
    state = fields.Selection([
        ('available', 'Available'),
        ('sold', 'Sold')
    ], default='available')

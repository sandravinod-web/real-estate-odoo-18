from odoo import models, fields, api

class CrmLead(models.Model):
    _inherit = "crm.lead"

    property_id = fields.Many2one("real.estate.property", string="Interested Property")

    @api.model
    def create(self, vals):
        if not vals.get('stage_id'):
            stage = self.env['crm.stage'].search([('name', '=', 'New')], limit=1)
            if stage:
                vals['stage_id'] = stage.id
        return super().create(vals)

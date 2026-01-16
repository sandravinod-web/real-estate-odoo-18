from odoo import http
from odoo.http import request

class RealEstateWebsite(http.Controller):

    @http.route('/properties', auth='public', website=True)
    def property_list(self, location=None, min_price=None, max_price=None):
        domain = [('state', '=', 'available')]

        if location:
            domain.append(('location_id', '=', int(location)))

        if min_price:
            domain.append(('price', '>=', float(min_price)))

        if max_price:
            domain.append(('price', '<=', float(max_price)))

        properties = request.env['real.estate.property'].sudo().search(domain)
        locations = request.env['property.location'].sudo().search([])

        return request.render(
            'real_estate_crm.property_list_template',
            {
                'properties': properties,
                'locations': locations
            }
        )

    @http.route('/property/<int:property_id>', auth='public', website=True)
    def property_detail(self, property_id):
        property_rec = request.env['real.estate.property'].sudo().browse(property_id)
        return request.render(
            'real_estate_crm.property_detail_template',
            {'property': property_rec}
        )

    @http.route('/property/lead', type='http', auth='public',
                website=True, csrf=False)
    def property_lead(self, **post):
        property_rec = request.env['real.estate.property'].sudo().browse(
            int(post.get('property_id'))
        )

        request.env['crm.lead'].sudo().create({
            'name': post.get('name'),
            'phone': post.get('phone'),
            'email_from': post.get('email'),
            'property_id': property_rec.id,
            'user_id': property_rec.agent_id.id,
            'type': 'opportunity',
        })
        return request.redirect('/properties')


from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    signature_finalized = fields.Boolean(string="Signature Finalized", default=False)

    signature_readonly = fields.Boolean(
        string="Signature Readonly",
        compute="_compute_signature_readonly",
        store=False,
    )

    @api.depends('signature_finalized')
    def _compute_signature_readonly(self):
        for order in self:
            order.signature_readonly = order.signature_finalized

    def write(self, vals):
        res = super().write(vals)
        for order in self:
            if 'signature' in vals and vals.get('signature') and order.signed_by and not order.signature_finalized:
                image_data = vals.get('signature')

                # Create attachment
                attachment = self.env['ir.attachment'].create({
                    'name': f'Signature_{order.name}.png',
                    'type': 'binary',
                    'datas': image_data,
                    'res_model': self._name,
                    'res_id': order.id,
                    'mimetype': 'image/png',
                })

                # Post message with image as attachment
                order.message_post(
                    body=f"Signed by {order.signed_by} on {fields.Datetime.now().strftime('%Y-%m-%d %H:%M:%S')}.",
                    subtype_xmlid='mail.mt_note',
                    attachment_ids=[attachment.id],
                )

                # Mark signature as finalized
                order.signature_finalized = True

        return res

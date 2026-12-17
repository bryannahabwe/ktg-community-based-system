from odoo import models, fields, api, _


class KtgMember(models.Model):
    _name = "ktg.member"
    _description = "KTG Member"

    name = fields.Char('Member Name', required=True)
    display_name = fields.Char('Display Name', compute='_compute_display_name')
    phone_number = fields.Char('Telephone Number')
    ktg_number = fields.Char('KTG Number', help="KTG Member Number", readonly="1", index=True)
    date_created = fields.Datetime('Date Created', readonly=True, default=fields.Datetime.now)
    drive_participated_in = fields.One2many('ktg.drive_participation', 'beneficiary', string='Drives Participated In')
    annual_subscriptions = fields.One2many('ktg.annual_subscription', 'beneficiary', string='Annual Subscription')
    drives_supported = fields.One2many('ktg.drive_setup', 'beneficiary', string='Drive Supported In')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals['ktg_number'] = self.env['ir.sequence'].next_by_code('ktg.member.number')
        return super().create(vals_list)

    @api.depends('name', 'ktg_number')
    def _compute_display_name(self):
        for record in self:
            name = '%s' % (record.name or '')
            ktg_number = '%s' % (record.ktg_number or '')
            record.display_name = _("%s ( %s )") % (name, ktg_number)

    def name_get(self):
        result = []
        for drive in self:
            name = drive.display_name
            result.append((drive.id, name))
        return result

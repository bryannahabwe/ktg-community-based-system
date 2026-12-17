from odoo.tests.common import TransactionCase


class TestKtg(TransactionCase):

    def setUp(self):
        super().setUp()
        self.member = self.env['ktg.member'].create({'name': 'Test Member'})
        self.year = self.env['ktg.financial_year'].create({'year': '2023'})

    def test_every_member_gets_their_own_number(self):
        members = self.env['ktg.member'].create([{'name': 'One'}, {'name': 'Two', 'ktg_number': 'chosen'}])
        numbers = (self.member | members).mapped('ktg_number')
        self.assertEqual(len(set(numbers)), 3)
        self.assertTrue(all(number.startswith('KTG ') for number in numbers))
        self.assertEqual(self.member.name_get()[0][1], 'Test Member ( %s )' % self.member.ktg_number)

    def test_records_carry_the_member_number(self):
        subscription = self.env['ktg.annual_subscription'].create({
            'beneficiary': self.member.id, 'financial_year': self.year.id})
        drive = self.env['ktg.drive_setup'].create({
            'name': 'School fees', 'beneficiary': self.member.id, 'financial_year': self.year.id})
        participation = self.env['ktg.drive_participation'].create({
            'beneficiary': self.member.id, 'drive': drive.id, 'amount': 5000})
        for record in (subscription, drive, participation):
            self.assertEqual(record.ktg_number, self.member.ktg_number)
        self.assertEqual(subscription.subscription, 20000)

    def test_report_shows_the_chosen_member_only(self):
        other = self.env['ktg.member'].create({'name': 'Someone Else'})
        drive = self.env['ktg.drive_setup'].create({
            'name': 'School fees', 'beneficiary': other.id, 'financial_year': self.year.id})
        self.env['ktg.drive_participation'].create([
            {'beneficiary': self.member.id, 'drive': drive.id, 'amount': 5000},
            {'beneficiary': other.id, 'drive': drive.id, 'amount': 7777}])
        wizard = self.env['ktg.member.report.wizard'].create({'member': self.member.id})
        # On a new Odoo the first report opens the page layout settings instead. Skip that here.
        action = wizard.with_context(discard_logo_check=True).print_report()

        report = self.env.ref('ktg_app.action_member_report')
        html = report._render_qweb_html(wizard.ids, data=action['data'])[0].decode()
        self.assertIn('Test Member', html)
        self.assertIn('5000', html)
        self.assertNotIn('7777', html)

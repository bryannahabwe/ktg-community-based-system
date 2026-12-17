# KTG member management

[![CI](https://github.com/bryannahabwe/ktg-community-based-system/actions/workflows/ci.yml/badge.svg)](https://github.com/bryannahabwe/ktg-community-based-system/actions/workflows/ci.yml)

An Odoo 14 app for KTG (Kebisoni Tumanyane Group), a community group in Kebisoni Subcounty, Rukungiri District,
Uganda. Its members meet, support each other and help develop the area.

The app replaces paper records. It keeps:

- **Members**, each with an automatic KTG number
- **Annual subscriptions**, with the year and the date of payment
- **Drives**, which are collections to support a member, and what each person gave
- **A PDF report** of one member's subscriptions and contributions

## Install it

Copy the `ktg_app` folder into your Odoo 14 addons folder, restart Odoo, update the apps list and install
"KTG Management Application".

## Tests

You need Docker. This installs the app in a temporary Odoo 14 and runs its tests:

```bash
./test.sh
```

## Limits

Every internal Odoo user can read, change and delete all records. A group with several administrators would
need separate roles first.

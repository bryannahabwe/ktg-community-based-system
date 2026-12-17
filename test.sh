#!/bin/sh
# Installs the app in a throwaway Odoo 14 and runs its tests.
set -eu
cd "$(dirname "$0")"
name="ktg-test-$$"
trap 'docker rm -f "$name-db" >/dev/null 2>&1; docker network rm "$name" >/dev/null 2>&1' EXIT
docker network create "$name" >/dev/null
docker run -d --name "$name-db" --network "$name" --network-alias db \
  -e POSTGRES_USER=odoo -e POSTGRES_PASSWORD=odoo -e POSTGRES_DB=postgres postgres:13-alpine >/dev/null
# Odoo 14 is only published for Intel, so Apple chips run it in emulation.
docker run --rm --platform linux/amd64 --network "$name" -v "$PWD/ktg_app:/mnt/extra-addons/ktg_app:ro" odoo:14.0 \
  odoo -d ktg_test -i ktg_app --test-enable --test-tags /ktg_app --stop-after-init --log-level=test

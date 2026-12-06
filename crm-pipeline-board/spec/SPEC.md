# crm-pipeline-board

## Goal

Ship a CRM deals pipeline board (stages, move deal, pipeline value, CSV export) as one accessible HTML file.

## Steps

1. Open `code/index.html` (no build): KPIs, add form, list/board, Export CSV.
2. Change the config JSON at the bottom of the file (fields, columns, KPIs, seed rows) for a new entity.
3. Tokens are shadcn/ui-style CSS variables; restyle by changing `--primary` etc. (see design-tokens).
4. Check: `python3 code/ui_check.py code/index.html outcome/fixtures/flow.json` (390/1280 px, no console errors, no sideways scroll, labels, add -> list -> export).

## Edge cases

- Data lives in memory; wire the form to the real API (or refflow) before production.
- Very wide tables scroll inside their card, not the page.

## Don'ts

- Don't copy NovaMotion or third-party designs into this file; reference by id.
- Don't hotlink fonts/scripts from CDNs (offline-safe single file).

## Check

`lp pack check design-systems-and-ui-kits/crm-pipeline-board` runs outcome/checks.yaml.

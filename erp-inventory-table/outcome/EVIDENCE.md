# Evidence: erp-inventory-table

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check erp-inventory-table`.

## Checks

```yaml
checks:
  - {"name": "ui-flow", "run": "python3 code/ui_check.py code/index.html outcome/fixtures/flow.json --shots outcome/out", "expect_stdout": "UI OK", "timeout": 180}
rubric:
  - "The outcome works for a real user: Ship an ERP inventory table (stock, reorder flags, add item, CSV export) as one accessible HTML file"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:30:08 | static-html | default | darwin-a8f040c2 | PASS | 2.52 |
| 2026-12-04T10:11:07 | static-html | default | darwin-a8f040c2 | PASS | 2.05 |
| 2026-12-04T17:56:21 | static-html | default | darwin-a8f040c2 | PASS | 1.51 |
| 2026-12-04T17:56:23 | static-html | default | darwin-a8f040c2 | PASS | 1.48 |
| 2026-12-04T17:56:24 | static-html | default | darwin-a8f040c2 | PASS | 1.93 |
| 2026-12-04T18:08:04 | static-html | default | darwin-a8f040c2 | PASS | 1.52 |
| 2026-12-04T18:08:05 | static-html | default | darwin-a8f040c2 | PASS | 1.4 |
| 2026-12-04T18:08:07 | static-html | default | darwin-a8f040c2 | PASS | 1.65 |

## Inputs (fixtures)

- `outcome/fixtures/flow.json`


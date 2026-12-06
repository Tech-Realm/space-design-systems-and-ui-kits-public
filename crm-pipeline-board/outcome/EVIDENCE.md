# Evidence: crm-pipeline-board

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check crm-pipeline-board`.

## Checks

```yaml
checks:
  - {"name": "ui-flow", "run": "python3 code/ui_check.py code/index.html outcome/fixtures/flow.json --shots outcome/out", "expect_stdout": "UI OK", "timeout": 180}
rubric:
  - "The outcome works for a real user: Ship a CRM deals pipeline board (stages, move deal, pipeline value, CSV export) as one accessible HTML file"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:30:05 | static-html | default | darwin-a8f040c2 | PASS | 2.11 |
| 2026-12-04T10:11:07 | static-html | default | darwin-a8f040c2 | PASS | 2.3 |
| 2026-12-04T17:56:21 | static-html | default | darwin-a8f040c2 | PASS | 1.47 |
| 2026-12-04T17:56:22 | static-html | default | darwin-a8f040c2 | PASS | 1.5 |
| 2026-12-04T17:56:24 | static-html | default | darwin-a8f040c2 | PASS | 1.82 |
| 2026-12-04T18:08:04 | static-html | default | darwin-a8f040c2 | PASS | 1.67 |
| 2026-12-04T18:08:05 | static-html | default | darwin-a8f040c2 | PASS | 1.4 |
| 2026-12-04T18:08:06 | static-html | default | darwin-a8f040c2 | PASS | 1.57 |

## Inputs (fixtures)

- `outcome/fixtures/flow.json`


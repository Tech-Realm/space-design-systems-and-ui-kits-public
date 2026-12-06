# Evidence: shadcn-tremor-setup

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check shadcn-tremor-setup`.

## Checks

```yaml
checks:
  - {"name": "components-json", "run": "python3 -c \"import json;d=json.load(open('code/components.json'));assert d['tailwind']['cssVariables'] and d['aliases']['ui'];print('COMPONENTS OK')\"", "expect_stdout": "COMPONENTS OK"}
  - {"name": "shadcn-cli-pinned", "run": "npx --yes shadcn@4.24.0 --help 2>&1 | head -5", "expect_regex": "(?i)usage|add|init", "timeout": 300, "network": true}
rubric:
  - "The outcome works for a real user: Set up a Next.js app with shadcn/ui components and Tremor charts, pinned versions, our tokens"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:30:32 | npx | default | darwin-a8f040c2 | PASS | 22.71 |
| 2026-12-04T10:11:09 | npx | default | darwin-a8f040c2 | PASS | 3.98 |
| 2026-12-04T17:56:24 | npx | default | darwin-a8f040c2 | PASS | 4.44 |
| 2026-12-04T17:56:27 | npx | default | darwin-a8f040c2 | PASS | 2.5 |
| 2026-12-04T17:56:30 | npx | default | darwin-a8f040c2 | PASS | 3.0 |
| 2026-12-04T18:08:06 | npx | default | darwin-a8f040c2 | PASS | 3.36 |
| 2026-12-04T18:08:08 | npx | default | darwin-a8f040c2 | PASS | 2.34 |
| 2026-12-04T18:08:21 | npx | default | darwin-a8f040c2 | PASS | 12.41 |


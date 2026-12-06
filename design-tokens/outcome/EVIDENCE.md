# Evidence: design-tokens

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check design-tokens`.

## Checks

```yaml
checks:
  - {"name": "tokens-build", "run": "mkdir -p outcome/out && python3 code/build_tokens.py outcome/fixtures/tokens.json outcome/out/tokens.css && grep -c -- '--primary:' outcome/out/tokens.css", "expect_regex": "TOKENS OK[\\s\\S]*2"}
  - {"name": "low-contrast-fails", "run": "python3 code/build_tokens.py outcome/fixtures/bad-tokens.json outcome/out/bad.css", "expect_exit": 1, "expect_regex": "muted-foreground on background"}
rubric:
  - "The outcome works for a real user: Turn design tokens into shadcn/Tailwind CSS variables and block colour pairs under WCAG AA contrast"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:30:05 | stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T10:11:05 | stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:56:20 | stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:56:20 | stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:56:20 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:08:02 | stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:08:02 | stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:08:02 | stdlib | default | darwin-a8f040c2 | PASS | 0.1 |

## Inputs (fixtures)

- `outcome/fixtures/bad-tokens.json`
- `outcome/fixtures/tokens.json`


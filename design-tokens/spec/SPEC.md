# design-tokens

## Goal

Turn design tokens into shadcn/Tailwind CSS variables and block colour pairs under WCAG AA contrast.

## Steps

1. Keep colours (HSL triplets, light + dark), radius and font in `tokens.json`; list the text/background pairs to check.
2. `python3 code/build_tokens.py tokens.json globals.css` writes :root/.dark variables with shadcn/ui names plus a Tailwind v4 `@theme inline` block.
3. Any pair under 4.5:1 fails the build.

## Edge cases

- Large text (24 px+) may use 3:1; keep body text at 4.5:1.

## Don'ts

- Don't hand-edit the generated CSS.

## Check

`lp pack check design-systems-and-ui-kits/design-tokens` runs outcome/checks.yaml.

# shadcn-tremor-setup

## Goal

Set up a Next.js app with shadcn/ui components and Tremor charts, pinned versions, our tokens.

## Steps

1. `sh code/setup.sh my-app` creates a Next.js app, writes our components.json and adds the base components with the pinned shadcn CLI.
2. Copy Tremor Raw chart components from tremor.so into `components/` (Apache-2.0; keep the licence header).
3. Generate `app/globals.css` variables with the design-tokens pack.
4. Port a template (admin-dashboard-template etc.) to these components.

## Edge cases

- create-next-app@latest moves; pin it if the template must be reproducible.
- Tremor's older npm package (@tremor/react) is in maintenance; use the copy-paste components.

## Don'ts

- Don't buy or copy Tailwind Plus (commercial) templates into our packs.

## Check

`lp pack check design-systems-and-ui-kits/shadcn-tremor-setup` runs outcome/checks.yaml.

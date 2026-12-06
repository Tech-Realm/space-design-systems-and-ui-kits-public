#!/bin/sh
# usage: sh code/setup.sh <app-dir>   (network; creates a new Next.js app)
set -e
APP=${1:?app dir}
npx --yes create-next-app@latest "$APP" --ts --tailwind --eslint --app --use-npm --no-src-dir --import-alias '@/*'
cp "$(dirname "$0")/components.json" "$APP/components.json"
cd "$APP"
npx --yes shadcn@4.24.0 add button card table input select badge dialog --yes
npm install recharts@2 --no-audit --no-fund  # Tremor Raw charts are copy-paste on top of Recharts
echo SETUP OK

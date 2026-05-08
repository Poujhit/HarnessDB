#!/bin/bash
set -e

#

REBUILD=false
if [[ "$1" == "--rebuild" ]]; then
  REBUILD=true
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

OPENCLAW_PLUGIN_SOURCE="$(dirname "$SCRIPT_DIR")/../examples/openclaw-plugin"
OPENCLAW_PLUGIN_DIR="$HOME/.openclaw/extensions/openviking"

echo "===  OpenClaw OpenViking  ==="
echo ": $OPENCLAW_PLUGIN_SOURCE"
echo ": $OPENCLAW_PLUGIN_DIR"

if [[ ! -d "$OPENCLAW_PLUGIN_SOURCE" ]]; then
  echo ": : $OPENCLAW_PLUGIN_SOURCE"
  exit 1
fi

if [[ "$REBUILD" == "false" ]]; then
  echo "..."
  rm -rf "$OPENCLAW_PLUGIN_DIR"

  echo "..."
  cp -r "$OPENCLAW_PLUGIN_SOURCE" "$OPENCLAW_PLUGIN_DIR"

  echo " tsconfig.json..."
  cp "$OPENCLAW_PLUGIN_SOURCE/tsconfig.json" "$OPENCLAW_PLUGIN_DIR/"

  echo "..."
  cd "$OPENCLAW_PLUGIN_DIR"
  npm install --include=dev
fi

echo " TypeScript..."
cd "$OPENCLAW_PLUGIN_DIR"
npx -p typescript tsc -p tsconfig.json

echo " OpenClaw..."
if command -v openclaw &> /dev/null; then
  openclaw gateway restart
  sleep 2
  echo ""
  echo "===  Ctrl+C  ==="
  openclaw logs --follow | grep -E "openviking|context-engine|error.*plugin" | head -10
else
  echo ": openclaw  OpenClaw"
fi
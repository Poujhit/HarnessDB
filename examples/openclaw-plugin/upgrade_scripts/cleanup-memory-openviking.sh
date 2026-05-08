#!/bin/bash
#
#
#   bash cleanup-legacy-openviking.sh
#
set -euo pipefail

OPENCLAW_DIR="${HOME}/.openclaw"
while [[ $# -gt 0 ]]; do
    case "$1" in
        --workdir) OPENCLAW_DIR="$2"; shift 2 ;;
        -h|--help)
            echo "$0 [--workdir <openclaw>]"
            exit 0 ;;
        *) echo "$1"; exit 1 ;;
    esac
done

CONFIG_FILE="${OPENCLAW_DIR}/openclaw.json"
LEGACY_PLUGIN_ID="memory-openviking"
BAK_SUFFIX=".pre-openviking-upgrade.bak"

info()  { printf '\033[0;32m[INFO] \033[0m%s\n' "$*"; }
warn()  { printf '\033[1;33m[WARN] \033[0m%s\n' "$*"; }
error() { printf '\033[0;31m[ERROR]\033[0m%s\n' "$*"; }

if ! command -v openclaw &>/dev/null; then
    error " openclaw  OpenClaw"
    exit 1
fi

if [ ! -d "${OPENCLAW_DIR}" ]; then
    error " OpenClaw ${OPENCLAW_DIR}"
    error "
    error "  bash $0 --workdir /your/openclaw/dir"
    exit 1
fi

if [ ! -f "${CONFIG_FILE}" ]; then
    error " OpenClaw ${CONFIG_FILE}"
    if [ "${OPENCLAW_DIR}" = "${HOME}/.openclaw" ]; then
        error " OpenClaw openclaw onboard"
        error "
        error "  bash $0 --workdir /your/openclaw/dir"
    else
        error " OpenClaw "
    fi
    exit 1
fi

info "OpenClaw ${OPENCLAW_DIR}"
info "${CONFIG_FILE}"
echo ""

# ============================================================
# ============================================================
info "Step 1:  OpenClaw gateway..."
if openclaw gateway stop 2>/dev/null; then
    info "gateway "
else
    warn "gateway ..."
fi
echo ""

# ============================================================
# ============================================================
info "Step 2: ..."

cp "${CONFIG_FILE}" "${CONFIG_FILE}${BAK_SUFFIX}"
info " ${CONFIG_FILE}${BAK_SUFFIX}"

LEGACY_PLUGIN_DIR="${OPENCLAW_DIR}/extensions/${LEGACY_PLUGIN_ID}"
if [ -d "${LEGACY_PLUGIN_DIR}" ]; then
    DISABLED_DIR="${OPENCLAW_DIR}/disabled-extensions"
    mkdir -p "${DISABLED_DIR}"
    mv "${LEGACY_PLUGIN_DIR}" "${DISABLED_DIR}/${LEGACY_PLUGIN_ID}-upgrade-backup"
    info " ${DISABLED_DIR}/${LEGACY_PLUGIN_ID}-upgrade-backup"
else
    warn " ${LEGACY_PLUGIN_DIR}"
fi
echo ""

# ============================================================
#
# ============================================================
info "Step 3:  openclaw.json ..."

if ! command -v node &>/dev/null; then
    error " node "
    error " ${CONFIG_FILE}"
    error "  1.  plugins.allow  \"${LEGACY_PLUGIN_ID}\""
    error "  2.  plugins.load.paths  ${LEGACY_PLUGIN_ID} "
    error "  3.  plugins.entries.${LEGACY_PLUGIN_ID} "
    error "  4.  plugins.slots.memory  \"none\""
    exit 1
fi

node -e "
const fs = require('fs');
const file = process.argv[1];
const pluginId = process.argv[2];

let cfg;
try {
  cfg = JSON.parse(fs.readFileSync(file, 'utf8'));
} catch (e) {
  console.error('JSON ' + e.message);
  process.exit(1);
}

const plugins = cfg.plugins;
if (!plugins) {
  console.log(' plugins ');
  process.exit(0);
}

if (Array.isArray(plugins.allow)) {
  plugins.allow = plugins.allow.filter(x => x !== pluginId);
}

if (Array.isArray(plugins.load?.paths)) {
  plugins.load.paths = plugins.load.paths.filter(x => !x.includes(pluginId));
}

if (plugins.entries && pluginId in plugins.entries) {
  delete plugins.entries[pluginId];
}

if (plugins.slots?.memory === pluginId) {
  plugins.slots.memory = 'none';
}

fs.writeFileSync(file, JSON.stringify(cfg, null, 2) + '\n');
" "${CONFIG_FILE}" "${LEGACY_PLUGIN_ID}"

info " plugins.allow  \"${LEGACY_PLUGIN_ID}\""
info " plugins.load.paths "
info " plugins.entries.${LEGACY_PLUGIN_ID}"
info " plugins.slots.memory  none"
echo ""

# ============================================================
# ============================================================
info " "
info ""
info " openviking "
info "  npm install -g openclaw-openviking-setup-helper && ov-install"
info ""
info ""
info "  openclaw gateway stop"
info "  cp ${CONFIG_FILE}${BAK_SUFFIX} ${CONFIG_FILE}"
info "  mv ${OPENCLAW_DIR}/disabled-extensions/${LEGACY_PLUGIN_ID}-upgrade-backup \\"
info "     ${OPENCLAW_DIR}/extensions/${LEGACY_PLUGIN_ID}"

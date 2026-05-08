#!/bin/bash
#
#
#   bash uninstall-openviking.sh
#
set -euo pipefail

info()  { printf '\033[0;32m[INFO] \033[0m%s\n' "$*"; }
warn()  { printf '\033[1;33m[WARN] \033[0m%s\n' "$*"; }
error() { printf '\033[0;31m[ERROR]\033[0m%s\n' "$*"; }

HOME_DIR="${HOME}"
OPENCLAW_DIR="${HOME_DIR}/.openclaw"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --workdir)
            if [[ $# -lt 2 || -z "${2:-}" || "${2:-}" == -* ]]; then
                error "--workdir "
                echo "$0 [--workdir <openclaw>]"
                exit 1
            fi
            OPENCLAW_DIR="$2"
            shift 2 ;;
        -h|--help)
            echo "$0 [--workdir <openclaw>]"
            exit 0 ;;
        *)
            error "$1"
            exit 1 ;;
    esac
done

CONFIG_FILE="${OPENCLAW_DIR}/openclaw.json"
PLUGIN_ID="openviking"
PLUGIN_DIR="${OPENCLAW_DIR}/extensions/${PLUGIN_ID}"
DISABLED_DIR="${OPENCLAW_DIR}/disabled-extensions"
PLUGIN_BACKUP_DIR="${DISABLED_DIR}/${PLUGIN_ID}-uninstall-backup-$(date +%Y%m%d%H%M%S)"
BAK_SUFFIX=".pre-openviking-uninstall.bak"

CONFIG_BACKUP_CREATED=0
PLUGIN_MOVED=0

rollback_on_error() {
    local exit_code="$?"
    trap - ERR

    error "..."

    if [ "${CONFIG_BACKUP_CREATED}" -eq 1 ] && [ -f "${CONFIG_FILE}${BAK_SUFFIX}" ]; then
        cp "${CONFIG_FILE}${BAK_SUFFIX}" "${CONFIG_FILE}" && warn " ${CONFIG_FILE}"
    fi

    if [ "${PLUGIN_MOVED}" -eq 1 ] && [ -d "${PLUGIN_BACKUP_DIR}" ] && [ ! -d "${PLUGIN_DIR}" ]; then
        mkdir -p "$(dirname "${PLUGIN_DIR}")"
        mv "${PLUGIN_BACKUP_DIR}" "${PLUGIN_DIR}" && warn " ${PLUGIN_DIR}"
    fi

    exit "${exit_code}"
}

trap 'rollback_on_error' ERR

if ! command -v openclaw &>/dev/null; then
    error " openclaw  OpenClaw"
    exit 1
fi

if ! command -v node &>/dev/null; then
    error " node  OpenClaw "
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
    if [ "${OPENCLAW_DIR}" = "${HOME_DIR}/.openclaw" ]; then
        error " OpenClaw openclaw onboard"
        error "
        error "  bash $0 --workdir /your/openclaw/dir"
    else
        error " OpenClaw "
    fi
    exit 1
fi

run_openclaw() {
    if [ "${OPENCLAW_DIR}" != "${HOME_DIR}/.openclaw" ]; then
        OPENCLAW_STATE_DIR="${OPENCLAW_DIR}" openclaw "$@"
    else
        openclaw "$@"
    fi
}

info "OpenClaw ${OPENCLAW_DIR}"
info "${CONFIG_FILE}"
info "OpenViking /"
echo ""

# ============================================================
# ============================================================
info "Step 1:  OpenClaw gateway..."
if run_openclaw gateway stop 2>/dev/null; then
    info "gateway "
else
    warn "gateway ..."
fi
echo ""

# ============================================================
# ============================================================
info "Step 2: ..."
cp "${CONFIG_FILE}" "${CONFIG_FILE}${BAK_SUFFIX}"
CONFIG_BACKUP_CREATED=1
info " ${CONFIG_FILE}${BAK_SUFFIX}"
echo ""

# ============================================================
# ============================================================
info "Step 3:  openclaw.json ..."

CONFIG_STATUS="$(
node - "${CONFIG_FILE}" "${PLUGIN_ID}" <<'NODE'
const fs = require('fs');

const file = process.argv[2];
const pluginId = process.argv[3];
const pluginPathPattern = new RegExp(pluginId, 'i');
const status = {
  plugins: 'missing',
  allow: 'skipped',
  loadPaths: 'skipped',
  entry: 'skipped',
  slot: 'skipped',
};

let cfg;
try {
  cfg = JSON.parse(fs.readFileSync(file, 'utf8'));
} catch (e) {
  console.error('JSON ' + e.message);
  process.exit(1);
}

const plugins = cfg.plugins;
if (!plugins) {
  console.log(`plugins=${status.plugins}`);
  console.log(`allow=${status.allow}`);
  console.log(`loadPaths=${status.loadPaths}`);
  console.log(`entry=${status.entry}`);
  console.log(`slot=${status.slot}`);
  process.exit(0);
}

status.plugins = 'present';

if (Array.isArray(plugins.allow)) {
  const nextAllow = plugins.allow.filter((x) => x !== pluginId);
  status.allow = nextAllow.length !== plugins.allow.length ? 'removed' : 'unchanged';
  plugins.allow = nextAllow;
} else {
  status.allow = 'unchanged';
}

if (Array.isArray(plugins.load?.paths)) {
  const nextPaths = plugins.load.paths.filter((x) => typeof x !== 'string' || !pluginPathPattern.test(x));
  status.loadPaths = nextPaths.length !== plugins.load.paths.length ? 'removed' : 'unchanged';
  plugins.load.paths = nextPaths;
} else {
  status.loadPaths = 'unchanged';
}

if (plugins.entries && pluginId in plugins.entries) {
  delete plugins.entries[pluginId];
  status.entry = 'removed';
} else {
  status.entry = 'unchanged';
}

if (plugins.slots?.contextEngine === pluginId) {
  plugins.slots.contextEngine = 'legacy';
  status.slot = 'rolled_back';
} else {
  status.slot = 'unchanged';
}

fs.writeFileSync(file, JSON.stringify(cfg, null, 2) + '\n');
console.log(`plugins=${status.plugins}`);
console.log(`allow=${status.allow}`);
console.log(`loadPaths=${status.loadPaths}`);
console.log(`entry=${status.entry}`);
console.log(`slot=${status.slot}`);
NODE
)"

PLUGINS_STATUS=""
ALLOW_STATUS=""
LOAD_PATHS_STATUS=""
ENTRY_STATUS=""
SLOT_STATUS=""
while IFS='=' read -r key value; do
    case "${key}" in
        plugins) PLUGINS_STATUS="${value}" ;;
        allow) ALLOW_STATUS="${value}" ;;
        loadPaths) LOAD_PATHS_STATUS="${value}" ;;
        entry) ENTRY_STATUS="${value}" ;;
        slot) SLOT_STATUS="${value}" ;;
    esac
done <<< "${CONFIG_STATUS}"

if [ "${PLUGINS_STATUS}" = "missing" ]; then
    warn "openclaw.json  plugins "
else
    if [ "${ALLOW_STATUS}" = "removed" ]; then
        info " plugins.allow  \"${PLUGIN_ID}\""
    else
        info "plugins.allow  \"${PLUGIN_ID}\""
    fi

    if [ "${LOAD_PATHS_STATUS}" = "removed" ]; then
        info " plugins.load.paths  ${PLUGIN_ID} "
    else
        info "plugins.load.paths  ${PLUGIN_ID} "
    fi

    if [ "${ENTRY_STATUS}" = "removed" ]; then
        info " plugins.entries.${PLUGIN_ID}"
    else
        info "plugins.entries.${PLUGIN_ID} "
    fi

    if [ "${SLOT_STATUS}" = "rolled_back" ]; then
        info " plugins.slots.contextEngine  legacy"
    else
        info "plugins.slots.contextEngine  ${PLUGIN_ID}"
    fi
fi
echo ""

# ============================================================
# ============================================================
info "Step 4:  OpenClaw memory  memory-core..."
run_openclaw plugins enable memory-core >/dev/null
info "openclaw plugins enable memory-core"
echo ""

# ============================================================
# ============================================================
info "Step 5: ..."
if [ -d "${PLUGIN_DIR}" ]; then
    mkdir -p "${DISABLED_DIR}"
    mv "${PLUGIN_DIR}" "${PLUGIN_BACKUP_DIR}"
    PLUGIN_MOVED=1
    info " ${PLUGIN_BACKUP_DIR}"
else
    warn " ${PLUGIN_DIR}"
fi
echo ""

# ============================================================
# ============================================================
info "Step 6:  OpenViking /..."
info " Python  openviking~/.openviking  openviking.env "
echo ""

# ============================================================
# ============================================================
info " "
info ""
info " OpenClaw "
info "  openclaw gateway start"
info "  openclaw gateway restart"
info "  openclaw gateway"
info ""
info ""
info "  1. openclaw gateway stop"
info "  2. cp ${CONFIG_FILE}${BAK_SUFFIX} ${CONFIG_FILE}"
if [ -d "${PLUGIN_BACKUP_DIR}" ]; then
    info "  3. mv ${PLUGIN_BACKUP_DIR} ${PLUGIN_DIR}"
fi
info ""
info " openviking "
info "  npm install -g openclaw-openviking-setup-helper && ov-install"

trap - ERR

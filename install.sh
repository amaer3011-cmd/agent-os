#!/usr/bin/env sh
# AgentOS installer wrapper (macOS/Linux). Usage: ./install.sh <target-dir> [--force]
set -eu
cd "$(dirname "$0")"
TARGET="${1:?Usage: ./install.sh <target-dir> [--force]}"
shift
exec python3 tools/install.py --target "$TARGET" "$@"

#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_SRC="${REPO_DIR}/skill"
TARGET_DIR="${HOME}/.agents/skills"
TARGET_LINK="${TARGET_DIR}/creative-guild"

mkdir -p "${TARGET_DIR}"

if [ -L "${TARGET_LINK}" ] || [ -e "${TARGET_LINK}" ]; then
  rm -rf "${TARGET_LINK}"
fi

ln -s "${SKILL_SRC}" "${TARGET_LINK}"
echo "Installed creative-guild skill symlink:"
echo "  ${TARGET_LINK} -> ${SKILL_SRC}"

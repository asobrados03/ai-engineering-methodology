#!/usr/bin/env bash
# Instala los adaptadores OpenCode en un repositorio consumidor y resuelve la
# ruta al repositorio canónico de metodología.
#
# Uso: FORCE=1 ./setup.sh /ruta/al/proyecto-consumidor [ruta-al-repo-canónico]
set -euo pipefail

target="${1:?Indica el directorio del proyecto consumidor}"
canonical="${2:-$(cd "$(dirname "$0")" && pwd)}"

target_root="$(cd "$target" && pwd)"
canonical="$(cd "$canonical" && pwd)"

if [ ! -d "$canonical/skills" ]; then
  echo "No se encontró la carpeta skills/ en $canonical" >&2
  exit 1
fi

destination="$target_root/.opencode/skills"
mkdir -p "$destination"

for skill_dir in "$canonical"/adapters/opencode/*/; do
  skill="$(basename "$skill_dir")"
  source="$skill_dir/SKILL.md"

  if [ ! -f "$source" ]; then
    echo "Sin SKILL.md en $skill_dir" >&2
    continue
  fi

  mkdir -p "$destination/$skill"
  output="$destination/$skill/SKILL.md"

  if [ -e "$output" ] && [ "${FORCE:-0}" != "1" ]; then
    echo "Omitido (FORCE=1 para sobrescribir): $output" >&2
    continue
  fi

  sed \
    -e "s|canonical_repo_path: <ruta al repositorio ai-engineering-methodology>|canonical_repo_path: $canonical|g" \
    -e "s|<canonical_repo_path>|$canonical|g" \
    "$source" > "$output"

  echo "Instalado: $output"
done

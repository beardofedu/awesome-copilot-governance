#!/usr/bin/env bash
set -euo pipefail

shopt -s dotglob nullglob
online=()
private=()

for input in .github/workflows/*; do
  if [[ -L "$input" ]]; then
    printf 'Symlinked workflow input is not supported: %q\n' "$input" >&2
    exit 1
  fi

  if [[ -f "$input" ]]; then
    case "$input" in
      *.yml|*.yaml) ;;
      *) continue ;;
    esac
  elif [[ ! -d "$input" ]]; then
    continue
  fi

  case "$input" in
    *[[:space:]]*|*\**|*\?*|*\[*|*\]*)
      printf 'Unsupported workflow path for zizmor-action: %q\n' "$input" >&2
      exit 1
      ;;
  esac

  case "$input" in
    .github/workflows/knowledge-base.yml|.github/workflows/knowledge-base-issue-artifact.yml)
      if [[ ! -f "$input" ]]; then
        echo "Knowledge Base workflow callers must be files." >&2
        exit 1
      fi
      private+=("$input")
      ;;
    *)
      online+=("$input")
      ;;
  esac
done

if (( ${#private[@]} != 2 )); then
  echo "Both Knowledge Base workflow callers must exist for zizmor analysis." >&2
  exit 1
fi
if (( ${#online[@]} == 0 )); then
  echo "No workflows found for online zizmor analysis." >&2
  exit 1
fi

printf 'online=%s\n' "${online[*]}"
printf 'private=%s\n' "${private[*]}"

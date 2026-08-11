#!/usr/bin/env bash
# PreToolUse hook: bloquea ediciones que remueven las validaciones
# obligatorias del handler de cupones (vencimiento y total resultante).
# Si el handler de cupones todavia no existe, no hay nada que chequear.

set -euo pipefail

HANDLER="src/api/cupones/cupones.handler.ts"

if [ ! -f "$HANDLER" ]; then
  exit 0
fi

missing=""

if ! grep -q "esCuponVencido(" "$HANDLER"; then
  missing="${missing}esCuponVencido "
fi

if ! grep -q "totalResultanteValido(" "$HANDLER"; then
  missing="${missing}totalResultanteValido "
fi

if [ -n "$missing" ]; then
  echo "Bloqueado: $HANDLER dejo de llamar a: $missing" >&2
  echo "Estas validaciones son obligatorias (ver CLAUDE.md / .claude/rules/cupones.md)." >&2
  exit 2
fi

exit 0

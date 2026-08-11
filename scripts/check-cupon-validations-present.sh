#!/usr/bin/env bash
# PreToolUse hook: bloquea ediciones que remueven las validaciones
# obligatorias del handler de cupones (vencimiento y total resultante).
# Si el handler de cupones todavia no existe, no hay nada que chequear.

set -euo pipefail

HANDLER="src/api/cupones/cupones_handler.py"

if [ ! -f "$HANDLER" ]; then
  exit 0
fi

missing=""

if ! grep -q "es_cupon_vencido(" "$HANDLER"; then
  missing="${missing}es_cupon_vencido "
fi

if ! grep -q "total_resultante_valido(" "$HANDLER"; then
  missing="${missing}total_resultante_valido "
fi

if [ -n "$missing" ]; then
  echo "Bloqueado: $HANDLER dejo de llamar a: $missing" >&2
  echo "Estas validaciones son obligatorias (ver CLAUDE.md / .claude/rules/cupones.md)." >&2
  exit 2
fi

exit 0

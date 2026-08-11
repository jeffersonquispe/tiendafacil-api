# TiendaFácil API

## Stack
FastAPI + Pydantic + pytest + httpx + ruff.

## Comandos
- `uvicorn src.main:app --reload` (dev)
- `ruff check .` (lint)
- `pytest` (tests)

## Estructura
Cada recurso vive en `src/api/<recurso>/` con 4 archivos:
`<recurso>_routes.py`, `<recurso>_handler.py`, `<recurso>_schema.py`, `<recurso>_test.py`

## Reglas de negocio
- Un cupón vencido se rechaza siempre con 400, nunca se aplica silenciosamente.
- Ningún descuento puede dejar el total de un pedido en negativo o en cero.
- Cada endpoint nuevo necesita un test de caso feliz y uno de validación fallida.

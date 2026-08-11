---
name: create-feature
description: Usar cuando se pide agregar un endpoint o recurso nuevo a TiendaFácil. Sigue el patrón de src/api/pedidos/ (routes, handler, schema, test).
---

# Crear una feature nueva en TiendaFácil

1. Confirmar el alcance del recurso o endpoint nuevo.
2. Mirar `src/api/pedidos/` como referencia de patrón.
3. Crear o actualizar el schema Pydantic correspondiente.
4. Actualizar el handler: recibir el modelo ya validado por FastAPI → validar reglas
   de negocio (vencimiento, monto mínimo, total no negativo) → tocar la base → responder.
5. Crear o actualizar el `APIRouter` correspondiente.
6. Agregar tests: caso feliz, cupón vencido, y descuento que dejaría el total en negativo.
7. No dar la tarea por terminada hasta que `pytest` pase.

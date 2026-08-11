# TiendaFácil API

## Comandos
- `npm run dev` / `npm run lint` / `npm test`

## Estructura
Cada recurso vive en `src/api/<recurso>/` con 4 archivos:
`<recurso>.routes.ts`, `<recurso>.handler.ts`, `<recurso>.schema.ts`, `<recurso>.test.ts`

## Reglas de negocio
- Un cupón vencido se rechaza siempre con 400, nunca se aplica silenciosamente.
- Ningún descuento puede dejar el total de un pedido en negativo o en cero.
- Cada endpoint nuevo necesita un test de caso feliz y uno de validación fallida.

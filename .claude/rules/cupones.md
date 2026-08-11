---
paths:
  - "src/api/**"
---
Al aplicar un cupón a un pedido: si el cupón está vencido, rechazar con 400.
Si el descuento resultante deja el total en 0 o negativo, rechazar con 400 y
no persistir el cambio.

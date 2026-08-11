from uuid import uuid4

from src.api.pedidos.pedidos_schema import Pedido, Producto

_pedidos: dict[str, Pedido] = {}


def _calcular_total(productos: list[Producto]) -> float:
    total = sum(p.precio * p.cantidad for p in productos)
    return round(total, 2)


def crear_pedido(productos: list[Producto]) -> Pedido:
    pedido = Pedido(id=str(uuid4()), productos=productos, total=_calcular_total(productos))
    _pedidos[pedido.id] = pedido
    return pedido


def obtener_pedido(pedido_id: str) -> Pedido | None:
    return _pedidos.get(pedido_id)


def listar_pedidos() -> list[Pedido]:
    return list(_pedidos.values())


def actualizar_total(pedido_id: str, nuevo_total: float) -> Pedido | None:
    pedido = _pedidos.get(pedido_id)
    if pedido is None:
        return None
    pedido.total = nuevo_total
    return pedido


def limpiar_pedidos() -> None:
    _pedidos.clear()

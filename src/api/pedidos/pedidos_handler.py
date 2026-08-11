from fastapi import HTTPException

from src.api.pedidos.pedidos_schema import CrearPedidoInput, Pedido
from src.api.pedidos.pedidos_store import crear_pedido, listar_pedidos, obtener_pedido


def post_pedido(datos: CrearPedidoInput) -> Pedido:
    return crear_pedido(datos.productos)


def get_pedido(pedido_id: str) -> Pedido:
    pedido = obtener_pedido(pedido_id)
    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido


def get_pedidos() -> list[Pedido]:
    return listar_pedidos()

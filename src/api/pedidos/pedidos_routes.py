from fastapi import APIRouter

from src.api.pedidos.pedidos_handler import get_pedido, get_pedidos, post_pedido
from src.api.pedidos.pedidos_schema import Pedido

router = APIRouter()

router.add_api_route(
    "/pedidos", post_pedido, methods=["POST"], response_model=Pedido, status_code=201
)
router.add_api_route("/pedidos", get_pedidos, methods=["GET"], response_model=list[Pedido])
router.add_api_route("/pedidos/{pedido_id}", get_pedido, methods=["GET"], response_model=Pedido)

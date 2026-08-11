import pytest
from fastapi.testclient import TestClient

from src.api.pedidos.pedidos_store import limpiar_pedidos
from src.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def _limpiar():
    limpiar_pedidos()


class TestPostPedidos:
    def test_crea_un_pedido_y_calcula_el_total_caso_feliz(self):
        res = client.post(
            "/pedidos",
            json={
                "productos": [
                    {"nombre": "Remera", "precio": 10, "cantidad": 2},
                    {"nombre": "Gorra", "precio": 15, "cantidad": 1},
                ]
            },
        )

        assert res.status_code == 201
        assert res.json()["total"] == 35
        assert res.json()["id"]

    def test_rechaza_un_pedido_sin_productos_con_400(self):
        res = client.post("/pedidos", json={"productos": []})

        assert res.status_code == 400

    def test_rechaza_un_producto_con_precio_negativo_con_400(self):
        res = client.post(
            "/pedidos",
            json={"productos": [{"nombre": "Remera", "precio": -10, "cantidad": 1}]},
        )

        assert res.status_code == 400


class TestGetPedidoPorId:
    def test_devuelve_un_pedido_existente(self):
        creado = client.post(
            "/pedidos",
            json={"productos": [{"nombre": "Remera", "precio": 10, "cantidad": 1}]},
        ).json()

        res = client.get(f"/pedidos/{creado['id']}")

        assert res.status_code == 200
        assert res.json()["id"] == creado["id"]

    def test_devuelve_404_si_el_pedido_no_existe(self):
        res = client.get("/pedidos/no-existe")

        assert res.status_code == 404

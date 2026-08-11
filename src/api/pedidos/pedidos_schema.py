from pydantic import BaseModel, Field


class Producto(BaseModel):
    nombre: str = Field(min_length=1)
    precio: float = Field(gt=0)
    cantidad: int = Field(gt=0)


class CrearPedidoInput(BaseModel):
    productos: list[Producto] = Field(min_length=1)


class Pedido(BaseModel):
    id: str
    productos: list[Producto]
    total: float

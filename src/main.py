from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from src.api.pedidos.pedidos_routes import router as pedidos_router

app = FastAPI(title="TiendaFacil API")

app.include_router(pedidos_router)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(
    _request: Request, exc: RequestValidationError
) -> JSONResponse:
    content = {"error": "Datos invalidos", "detalles": exc.errors()}
    return JSONResponse(status_code=400, content=content)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

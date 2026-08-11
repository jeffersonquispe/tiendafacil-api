import request from "supertest";
import { app } from "../../app";
import { limpiarPedidos } from "./pedidos.store";

beforeEach(() => {
  limpiarPedidos();
});

describe("POST /pedidos", () => {
  it("crea un pedido y calcula el total (caso feliz)", async () => {
    const res = await request(app)
      .post("/pedidos")
      .send({
        productos: [
          { nombre: "Remera", precio: 10, cantidad: 2 },
          { nombre: "Gorra", precio: 15, cantidad: 1 },
        ],
      });

    expect(res.status).toBe(201);
    expect(res.body.total).toBe(35);
    expect(res.body.id).toBeDefined();
  });

  it("rechaza un pedido sin productos con 400", async () => {
    const res = await request(app).post("/pedidos").send({ productos: [] });

    expect(res.status).toBe(400);
  });

  it("rechaza un producto con precio negativo con 400", async () => {
    const res = await request(app)
      .post("/pedidos")
      .send({ productos: [{ nombre: "Remera", precio: -10, cantidad: 1 }] });

    expect(res.status).toBe(400);
  });
});

describe("GET /pedidos/:id", () => {
  it("devuelve un pedido existente", async () => {
    const creado = await request(app)
      .post("/pedidos")
      .send({ productos: [{ nombre: "Remera", precio: 10, cantidad: 1 }] });

    const res = await request(app).get(`/pedidos/${creado.body.id}`);

    expect(res.status).toBe(200);
    expect(res.body.id).toBe(creado.body.id);
  });

  it("devuelve 404 si el pedido no existe", async () => {
    const res = await request(app).get("/pedidos/no-existe");

    expect(res.status).toBe(404);
  });
});

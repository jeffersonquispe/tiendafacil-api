import { Router } from "express";
import { getPedido, getPedidos, postPedido } from "./pedidos.handler";

export const pedidosRouter = Router();

pedidosRouter.post("/pedidos", postPedido);
pedidosRouter.get("/pedidos", getPedidos);
pedidosRouter.get("/pedidos/:id", getPedido);

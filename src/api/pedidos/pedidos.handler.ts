import type { Request, Response } from "express";
import { CrearPedidoSchema } from "./pedidos.schema";
import { crearPedido, listarPedidos, obtenerPedido } from "./pedidos.store";

export function postPedido(req: Request, res: Response): void {
  const parsed = CrearPedidoSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "Pedido invalido", detalles: parsed.error.flatten() });
    return;
  }

  const pedido = crearPedido(parsed.data.productos);
  res.status(201).json(pedido);
}

export function getPedido(req: Request, res: Response): void {
  const pedido = obtenerPedido(req.params.id);
  if (!pedido) {
    res.status(404).json({ error: "Pedido no encontrado" });
    return;
  }
  res.status(200).json(pedido);
}

export function getPedidos(_req: Request, res: Response): void {
  res.status(200).json(listarPedidos());
}

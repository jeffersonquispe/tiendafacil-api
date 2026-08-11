import { randomUUID } from "crypto";
import type { Pedido, Producto } from "./pedidos.schema";

const pedidos = new Map<string, Pedido>();

function calcularTotal(productos: Producto[]): number {
  const total = productos.reduce((acc, p) => acc + p.precio * p.cantidad, 0);
  return Math.round(total * 100) / 100;
}

export function crearPedido(productos: Producto[]): Pedido {
  const pedido: Pedido = {
    id: randomUUID(),
    productos,
    total: calcularTotal(productos),
  };
  pedidos.set(pedido.id, pedido);
  return pedido;
}

export function obtenerPedido(id: string): Pedido | undefined {
  return pedidos.get(id);
}

export function listarPedidos(): Pedido[] {
  return Array.from(pedidos.values());
}

export function actualizarTotal(id: string, nuevoTotal: number): Pedido | undefined {
  const pedido = pedidos.get(id);
  if (!pedido) return undefined;
  pedido.total = nuevoTotal;
  return pedido;
}

export function limpiarPedidos(): void {
  pedidos.clear();
}

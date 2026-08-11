import { z } from "zod";

export const ProductoSchema = z.object({
  nombre: z.string().min(1),
  precio: z.number().positive(),
  cantidad: z.number().int().positive(),
});

export const CrearPedidoSchema = z.object({
  productos: z.array(ProductoSchema).min(1),
});

export type Producto = z.infer<typeof ProductoSchema>;
export type CrearPedidoInput = z.infer<typeof CrearPedidoSchema>;

export interface Pedido {
  id: string;
  productos: Producto[];
  total: number;
}

import express from "express";
import { pedidosRouter } from "./api/pedidos/pedidos.routes";

export const app = express();

app.use(express.json());
app.use(pedidosRouter);

app.get("/health", (_req, res) => {
  res.status(200).json({ status: "ok" });
});

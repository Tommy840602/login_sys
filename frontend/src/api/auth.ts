import api from "./axios";

export const login = (payload: any) =>
  api.post("/api/v1/auth/login", payload);

export const register = (payload: any) =>
  api.post("/api/v1/auth/register", payload);
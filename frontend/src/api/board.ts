import api from "./axios";

export const getPosts = () => api.get("/api/v1/posts");

export const createPost = (content: string) =>
  api.post("/api/v1/posts", { content });

export const deletePost = (id: string) =>
  api.delete(`/api/v1/posts/${id}`);
import { defineStore } from "pinia";
import * as api from "../api/board";

export const useBoardStore = defineStore("board", {
  state: () => ({
    posts: [],
  }),

  actions: {
    async load() {
      const { data } = await api.getPosts();
      this.posts = data;
    },

    async create(content: string) {
      await api.createPost(content);
      await this.load();
    },

    async remove(id: string) {
      await api.deletePost(id);
      await this.load();
    },
  },
});
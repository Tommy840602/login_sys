import { defineStore } from "pinia";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    accessToken: localStorage.getItem("access_token") || "",
    refreshToken: localStorage.getItem("refresh_token") || "",
    role: localStorage.getItem("role") || "visitor",
  }),
  getters: {
    isAuthenticated: (state) => !!state.accessToken,
  },
  actions: {
    setAuth(accessToken: string, refreshToken: string, role: string) {
      this.accessToken = accessToken;
      this.refreshToken = refreshToken;
      this.role = role;
      localStorage.setItem("access_token", accessToken);
      localStorage.setItem("refresh_token", refreshToken);
      localStorage.setItem("role", role);
    },
    logout() {
      this.accessToken = "";
      this.refreshToken = "";
      this.role = "visitor";
      localStorage.removeItem("access_token");
      localStorage.removeItem("refresh_token");
      localStorage.removeItem("role");
    },
  },
});
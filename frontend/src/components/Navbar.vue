<template>
  <nav>
    <router-link to="/">留言板</router-link>

    <span v-if="auth.isAuthenticated">
      [{{ auth.role }}]
      <button @click="logout">登出</button>
    </span>

    <span v-else>
      <router-link to="/login">登入</router-link>
      <router-link to="/register">註冊</router-link>
    </span>
  </nav>
</template>

<script setup lang="ts">
import { useAuthStore } from "../stores/auth";
import { useRouter } from "vue-router";

const auth = useAuthStore();
const router = useRouter();

const logout = () => {
  auth.logout();
  router.push("/login");
};

</script>
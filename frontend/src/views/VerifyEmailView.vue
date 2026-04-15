<template>
  <div>
    <h1>Email 驗證中...</h1>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from "vue";
import { useRoute } from "vue-router";
import api from "../api/axios";

const route = useRoute();

onMounted(async () => {
  const token = route.query.token as string;
  if (token) {
    await api.get(`/api/v1/auth/verify-email?token=${encodeURIComponent(token)}`);
    alert("Email 驗證成功");
  }
});
</script>
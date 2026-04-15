<template>
  <div>
    <h2>登入成功，導向中...</h2>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const route = useRoute();
const router = useRouter();
const auth = useAuthStore();

onMounted(() => {
  const access = route.query.access_token as string;
  const refresh = route.query.refresh_token as string;
  const role = route.query.role as string;

  if (access) {
    auth.setAuth(access, refresh, role);
  }

  router.push("/");
});
</script>
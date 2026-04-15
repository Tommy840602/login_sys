<template>
  <div>
    <h1>Admin 管理</h1>

    <div v-for="u in users" :key="u.id">
      {{ u.email }} - {{ u.role }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import api from "../api/axios";

const users = ref([]);

onMounted(async () => {
  const { data } = await api.get("/api/v1/admin/users");
  users.value = data;
});
</script>
<template>
  <div class="oauth-buttons">
    <a :href="`${apiBase}/api/v1/oauth/google/login`">Google 登入</a>
    <a :href="`${apiBase}/api/v1/oauth/github/login`">GitHub 登入</a>
    <a :href="`${apiBase}/api/v1/oauth/microsoft/login`">Outlook 登入</a>
  </div>
</template>

<script setup lang="ts">
const apiBase = "http://localhost:8000";
</script>
<template>
  <div v-for="p in posts" :key="p.id" class="post">
    <div>{{ p.content }}</div>

    <button v-if="isAdmin" @click="$emit('delete', p.id)">
      刪除
    </button>
  </div>
</template>

<script setup lang="ts">
defineProps({
  posts: Array,
  isAdmin: Boolean,
});
</script>
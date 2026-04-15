<template>
  <div>
    <textarea v-model="content" placeholder="輸入留言"></textarea>
    <button @click="submit">送出</button>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";

const emit = defineEmits(["submit"]);

const content = ref("");

const submit = () => {
  if (!content.value.trim()) return;
  emit("submit", content.value);
  content.value = "";
};
</script>
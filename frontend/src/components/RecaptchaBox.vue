<template>
  <div
    class="g-recaptcha"
    :data-sitekey="siteKey"
    data-callback="onRecaptchaSuccess"
  ></div>
</template>

<script setup lang="ts">
import { onMounted } from "vue";

const props = defineProps<{
  onToken: (token: string) => void;
}>();

const siteKey = import.meta.env.VITE_RECAPTCHA_SITE_KEY || "your-site-key";

declare global {
  interface Window {
    onRecaptchaSuccess: (token: string) => void;
  }
}

onMounted(() => {
  window.onRecaptchaSuccess = (token: string) => props.onToken(token);

  const s = document.createElement("script");
  s.src = "https://www.google.com/recaptcha/api.js";
  s.async = true;
  s.defer = true;
  document.head.appendChild(s);
});
</script>
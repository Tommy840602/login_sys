<template>
  <div>
    <h1>登入</h1>
    <form @submit.prevent="submit">
      <input v-model="email" type="email" placeholder="Email" />
      <input v-model="password" type="password" placeholder="Password" />
      <RecaptchaBox :onToken="setRecaptchaToken" />
      <button type="submit">登入</button>
    </form>
    <OAuthButtons />
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api/axios";
import { useAuthStore } from "../stores/auth";
import OAuthButtons from "../components/OAuthButtons.vue";
import RecaptchaBox from "../components/RecaptchaBox.vue";

const auth = useAuthStore();
const router = useRouter();

const email = ref("");
const password = ref("");
const recaptchaToken = ref("");

const setRecaptchaToken = (token: string) => {
  recaptchaToken.value = token;
};

const submit = async () => {
  const { data } = await api.post("/api/v1/auth/login", {
    email: email.value,
    password: password.value,
    recaptcha_token: recaptchaToken.value,
  });

  auth.setAuth(data.access_token, data.refresh_token, data.role);
  router.push("/");
};
</script>
<template>
  <div>
    <h1>註冊</h1>
    <form @submit.prevent="submit">
      <input v-model="email" type="email" placeholder="Email" />
      <input v-model="password" type="password" placeholder="Password" />
      <input v-model="phone" type="text" placeholder="Phone" />
      <RecaptchaBox :onToken="setRecaptchaToken" />
      <button type="submit">註冊</button>
    </form>
    <OAuthButtons />
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import api from "../api/axios";
import OAuthButtons from "../components/OAuthButtons.vue";
import RecaptchaBox from "../components/RecaptchaBox.vue";

const email = ref("");
const password = ref("");
const phone = ref("");
const recaptchaToken = ref("");

const setRecaptchaToken = (token: string) => {
  recaptchaToken.value = token;
};

const submit = async () => {
  await api.post("/api/v1/auth/register", {
    email: email.value,
    password: password.value,
    phone: phone.value,
    recaptcha_token: recaptchaToken.value,
  });
  alert("註冊成功，請收信並驗證手機");
};
</script>
<template>
  <div>
    <h1>手機驗證</h1>
    <input v-model="phone" placeholder="Phone" />
    <button @click="sendOtp">發送 OTP</button>

    <input v-model="code" placeholder="OTP Code" />
    <button @click="verifyOtp">驗證 OTP</button>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import api from "../api/axios";

const phone = ref("");
const code = ref("");

const sendOtp = async () => {
  await api.post("/api/v1/auth/send-sms", { phone: phone.value });
  alert("OTP 已發送");
};

const verifyOtp = async () => {
  await api.post("/api/v1/auth/verify-sms", {
    phone: phone.value,
    code: code.value,
  });
  alert("手機驗證成功");
};
</script>
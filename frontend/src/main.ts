import { createApp } from "vue";
import { createPinia } from "pinia";

import App from "./App.vue";
import router from "./router";

import "./styles/main.css";

const app = createApp(App);

app.use(createPinia());   // ⭐先 Pinia
app.use(router);          // ⭐再 Router

app.mount("#app");
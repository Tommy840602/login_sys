import { createRouter, createWebHistory } from "vue-router";

// ⚠️ 路徑要確認存在
import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";
import BoardView from "../views/BoardView.vue";
import AdminView from "../views/AdminView.vue";
import VerifyEmailView from "../views/VerifyEmailView.vue";
import VerifyPhoneView from "../views/VerifyPhoneView.vue";
import OAuthSuccessView from "../views/OAuthSuccessView.vue";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", component: BoardView },
    { path: "/login", component: LoginView },
    { path: "/register", component: RegisterView },
    { path: "/verify-email", component: VerifyEmailView },
    { path: "/verify-phone", component: VerifyPhoneView },
    { path: "/oauth-success", component: OAuthSuccessView },
    { path: "/admin", component: AdminView },
  ],
});

export default router;
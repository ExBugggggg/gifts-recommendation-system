import { createRouter, createWebHistory } from "vue-router";

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      redirect: "/loving-voice/home",
    },
    {
      path: "/loving-voice",
      // component: () => import('@/views/menu/Lovinghome.vue')
      component: () => import("@/views/MainLayout.vue"),
      children: [
        {
          path: "home",
          name: "home",
          component: () => import("@/views/menu/HomeView.vue"),
        },
        {
          path: "account",
          name: "account",
          component: () => import("@/views/account/AccountView.vue"),
        },
        {
          path: "login",
          name: "login",
          component: () => import("@/views/account/LoginView.vue"),
        },
        {
          path: "custom-service",
          name: "customService",
          component: () => import("@/views/menu/CustomServiceView.vue"),
        },
        {
          path: "about",
          name: "about",
          component: () => import("@/views/menu/AboutView.vue"),
        },
        {
          path: "cart",
          name: "cart",
          component: () => import("@/views/menu/CartView.vue"),
        },
        {
          path: "register",
          name: "register",
          component: () => import("@/views/account/RegisterView.vue"),
        },
        {
          path: "featured-series",
          name: "FeaturedSeries",
          component: () => import("@/views/menu/FeaturedSeriesView.vue"),
        },
        {
          path: "engagement-series",
          name: "EngagementSeries",
          component: () => import("@/views/menu/EngagementSeriesView.vue"),
        },
      ],
    },
    {
      path: "/announcement",
      name: "announcement",
      component: () => import("@/views/AnnouncementView.vue"),
    },
    {
      path: "/faq",
      name: "faq",
      component: () => import("@/views/menu/FAQ.vue"),
    },
    {
      path: "/chat",
      name: "chat",
      component: () => import("@/views/chat/ChatView.vue"),
    },
    {
      path: "/chat-introduce",
      name: "chatIntroduce",
      component: () => import("@/views/chat/ChatIntroduceView.vue"),
    },
  ],
});

export default router;

<!--我的账户订单页面-->
<template>
  <main class="container mx-auto px-4 py-8">
    <h1 class="text-3xl font-bold mb-8">我的账户</h1>

    <div class="flex gap-8">
      <!-- 左侧导航 -->
      <div class="w-1/4 bg-gray-50 p-6 rounded-lg">
        <div class="mb-8">
          <h2 class="text-xl font-semibold mb-4">客户服务</h2>
          <div class="space-y-4">
            <p class="text-lg">
              欢迎您，<span v-if="!userStore.isUserLoggedIn">请先登录。</span
              ><span v-else
                >{{ userStore.fullName }}{{ userStore.userGender }}</span
              >
            </p>
            <hr class="my-2" />
            <router-link
              :to="{ name: 'account', query: { queryTitle: 'order' } }"
              class="flex items-center text-gray-600 hover:text-black"
            >
              <svg
                class="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
                />
              </svg>
              我的订单
            </router-link>
            <router-link
              :to="{ name: 'account', query: { queryTitle: 'personal-info' } }"
              class="flex items-center text-gray-600 hover:text-black"
            >
              <svg
                class="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"
                />
              </svg>
              个人信息
            </router-link>
            <router-link
              :to="{ name: 'account', query: { queryTitle: 'wishlist' } }"
              class="flex items-center text-gray-600 hover:text-black"
            >
              <svg
                class="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"
                />
              </svg>
              心愿清单
            </router-link>
            <router-link
              :to="{ name: 'account', query: { queryTitle: 'address' } }"
              class="flex items-center text-gray-600 hover:text-black"
            >
              <svg
                class="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"
                />
              </svg>
              地址管理
            </router-link>
            <router-link
              :to="{ name: 'account', query: { queryTitle: 'query-order' } }"
              class="flex items-center text-gray-600 hover:text-black"
            >
              <svg
                class="w-5 h-5 mr-2"
                fill="none"
                stroke="currentColor"
                viewBox="0 0 24 24"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"
                />
              </svg>
              订单查询
            </router-link>
          </div>
        </div>
        <button
          v-if="userStore.isUserLoggedIn"
          @click="userStore.logout()"
          class="w-full bg-black text-white py-2 rounded"
        >
          退出登录
        </button>
        <button
          v-else
          @click="$router.push({ name: 'login' })"
          class="w-full bg-black text-white py-2 rounded"
        >
          登&nbsp;&nbsp;录
        </button>
      </div>

      <!-- 右侧内容 -->
      <OrderComponent
        v-if="
          route.query.queryTitle === '' || route.query.queryTitle === 'order'
        "
      />
      <AddressComponent v-else-if="route.query.queryTitle === 'address'" />
      <PersonalInfoComponent
        v-else-if="route.query.queryTitle === 'personal-info'"
      />
      <WishlistComponent v-else-if="route.query.queryTitle === 'wishlist'" />
      <QueryOrderComponent
        v-else-if="route.query.queryTitle === 'query-order'"
      />
    </div>
  </main>
</template>

<script setup>
import { onMounted } from "vue";
import { useRoute } from "vue-router";
import { useUserStore } from "@stores/userStore";
import OrderComponent from "@components/account/OrderComponent.vue";
import AddressComponent from "@components/account/AddressComponent.vue";
import PersonalInfoComponent from "@components/account/PersonalInfoComponent.vue";
import WishlistComponent from "@components/account/WishlistComponent.vue";
import QueryOrderComponent from "@components/account/QueryOrderComponent.vue";

const route = useRoute();
const userStore = useUserStore();

onMounted(() => {});
</script>

<style scoped>
@import "../../assets/css/main.css";

/* 品牌名称字体 */
h1 {
  font-family: "Times New Roman", serif;
  letter-spacing: 0.5px;
}

/* 导航菜单项间距 */
nav a {
  letter-spacing: 1px;
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  position: relative;
}
</style>

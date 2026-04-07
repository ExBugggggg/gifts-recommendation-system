<template>
  <!-- 页面主容器 -->
  <div class="bg-white">
    <!-- 顶部导航栏 -->
    <header class="mt-2.5">
      <div class="container mx-auto px-4 flex items-center justify-between">
        <!-- 左侧功能区域：搜索、位置、客服 -->
        <div class="flex items-center space-x-8">
          <!-- 搜索框 -->
          <div
            @click="openModal('search')"
            class="text-gray-500 cursor-pointer"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607Z"
              />
            </svg>
          </div>
          <!-- 类别图标 -->
          <div
            class="text-gray-500 cursor-pointer"
            @click="openModal('category')"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M8.25 6.75h12M8.25 12h12m-12 5.25h12M3.75 6.75h.007v.008H3.75V6.75Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0ZM3.75 12h.007v.008H3.75V12Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm-.375 5.25h.007v.008H3.75v-.008Zm.375 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"
              />
            </svg>
          </div>
          <!-- 位置图标 -->
          <div
            class="text-gray-500 cursor-pointer"
            @click="isPopupVisible = true"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"
              />
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1 1 15 0Z"
              />
            </svg>
          </div>
          <!-- 客服图标 -->
          <router-link to="/chat-introduce" class="text-gray-500">
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M20.25 8.511c.884.284 1.5 1.128 1.5 2.097v4.286c0 1.136-.847 2.1-1.98 2.193-.34.027-.68.052-1.02.072v3.091l-3-3c-1.354 0-2.694-.055-4.02-.163a2.115 2.115 0 0 1-.825-.242m9.345-8.334a2.126 2.126 0 0 0-.476-.095 48.64 48.64 0 0 0-8.048 0c-1.131.094-1.976 1.057-1.976 2.192v4.286c0 .837.46 1.58 1.155 1.951m9.345-8.334V6.637c0-1.621-1.152-3.026-2.76-3.235A48.455 48.455 0 0 0 11.25 3c-2.115 0-4.198.137-6.24.402-1.608.209-2.76 1.614-2.76 3.235v6.226c0 1.621 1.152 3.026 2.76 3.235.577.075 1.157.14 1.74.194V21l4.155-4.155"
              />
            </svg>
          </router-link>
        </div>
        <!-- 右侧功能区域：用户、收藏、购物车 -->
        <div class="flex items-center space-x-8">
          <!-- 用户图标 -->
          <router-link
            :to="{ name: 'login' }"
            class="text-gray-500"
            @click="toggleUserMenu"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M15.75 6a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0ZM4.501 20.118a7.5 7.5 0 0 1 14.998 0A17.933 17.933 0 0 1 12 21.75c-2.676 0-5.216-.584-7.499-1.632Z"
              />
            </svg>
          </router-link>
          <!-- 收藏图标 -->
          <div
            class="text-gray-500 cursor-pointer"
            @click="isPopupVisible = true"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12Z"
              />
            </svg>
          </div>
          <!-- 购物袋图标 -->
          <router-link
            :to="{ name: 'cart' }"
            class="text-gray-500"
            @click="toggleCart"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
              stroke-width="1.5"
              stroke="currentColor"
              class="size-6"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                d="M15.75 10.5V6a3.75 3.75 0 1 0-7.5 0v4.5m11.356-1.993 1.263 12c.07.665-.45 1.243-1.119 1.243H4.25a1.125 1.125 0 0 1-1.12-1.243l1.264-12A1.125 1.125 0 0 1 5.513 7.5h12.974c.576 0 1.059.435 1.119 1.007ZM8.625 10.5a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm7.5 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Z"
              />
            </svg>
          </router-link>
        </div>
      </div>

      <!-- 品牌名称 -->
      <div class="text-center">
        <h1 class="text-4xl font-light text-black-800">Loving Voice</h1>
      </div>

      <!-- 主导航菜单 -->
      <nav>
        <div class="container mx-auto flex justify-center text-sm">
          <router-link
            v-for="(item, index) in navItems"
            :key="index"
            :to="item.route"
            href="#"
            class="px-6 py-3 text-black-900 hover:text-red-900"
            :class="{ 'text-red-900': activeNavItem === index }"
            @click.prevent="activeNavItem = index"
          >
            {{ item.label }}
          </router-link>
        </div>
      </nav>
    </header>

    <!-- 页面主要内容区域 -->
    <main class="container mx-auto px-4 py-1">
      <RouterView />
    </main>

    <!-- 页脚区域 -->
    <footer class="border-t border-gray pt-8 pb-4">
      <div class="container mx-auto px-4">
        <!-- 页脚导航链接 -->
        <div class="grid grid-cols-4 gap-8 mb-8">
          <div v-for="(section, index) in footerSections" :key="index">
            <ul class="space-y-2 text-sm text-black-600">
              <li v-for="(link, linkIndex) in section.links" :key="linkIndex">
                <a v-if="link.url" href="#" class="hover:text-red-600">{{
                  link.text
                }}</a>
                <div v-else class="flex items-center">
                  <img :src="link.icon" class="h-6 w-6 mr-2" />
                  <span>{{ link.text }}</span>
                </div>
              </li>
            </ul>
          </div>
        </div>

        <!-- 版权信息 -->
        <div
          class="text-center text-xs text-gray-500 pt-4 border-t border-black-800"
        >
          <p>{{ copyright }}</p>
        </div>
      </div>
    </footer>

    <!-- 功能弹窗组件 -->
    <div
      v-if="isPopupVisible"
      class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
    >
      <div class="bg-white rounded-lg p-8 max-w-md w-full mx-4">
        <div class="text-center">
          <h3 class="text-xl font-semibold mb-4">温馨提示</h3>
          <p class="text-gray-600 mb-6">该功能暂未开放，敬请期待！</p>
          <button
            @click="closePopup"
            class="bg-black text-white px-6 py-2 rounded-lg hover:bg-gray-800 transition-colors"
          >
            确定
          </button>
        </div>
      </div>
    </div>

    <!-- 搜索功能弹窗 -->
    <div
      v-if="isSearchPopupVisible"
      class="absolute top-10 w-full z-50 bg-opacity-50"
    >
      <SearchComponent />
    </div>
    <div
      v-if="isCategoryPopupVisible"
      class="absolute top-10 w-full z-50 bg-opacity-50"
    >
      <CategoryComponent />
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from "vue";
import SearchComponent from "@components/modal/SearchComponent.vue";
import CategoryComponent from "@components/modal/CategoryComponent.vue";
// 导航菜单配置
const navItems = [
  { label: "首页", route: "home" },
  { label: "主打系列", route: "featured-series" },
  { label: "订婚系列", route: "engagement-series" },
  { label: "特别定制服务", route: "custom-service" },
  { label: "关于我们", route: "about" },
];
const copyright = ref(
  "©版权所有法律声明及隐私权政策·知识产权新ICP备 05003017号新公网安备：65010402001003号"
);
const isSearchPopupVisible = ref(false);
const isCategoryPopupVisible = ref(false);
// 当前激活的导航项
const activeNavItem = ref(0);

const openModal = (type) => {
  if (type === "search") {
    isSearchPopupVisible.value = !isSearchPopupVisible.value;
    isCategoryPopupVisible.value = false;
  } else if (type === "category") {
    isCategoryPopupVisible.value = !isCategoryPopupVisible.value;
    isSearchPopupVisible.value = false;
  }
};

const toggleCart = () => {
  // 购物车逻辑
};

// 用户菜单相关功能
const toggleUserMenu = () => {
  // 用户菜单逻辑
};

// 在script setup部分添加弹窗相关的代码
const isPopupVisible = ref(false);
const currentPopupType = ref(null);

const closePopup = () => {
  isPopupVisible.value = false;
  currentPopupType.value = null;
};

// 页脚
const footerSections = reactive([
  {
    links: [
      { text: "常见问题", url: "#" },
      { text: "服务", url: "#" },
      { text: "关于情深声", url: "/loving-voice/about" },
    ],
  },
  {
    links: [
      { text: "查找店铺", url: "#" },
      { text: "法律条款", url: "#" },
    ],
  },
  {
    links: [
      { text: "社交网络", url: "#" },
      { text: "小红书", url: "#" },
      { text: "微信", url: "#" },
      { text: "微博", url: "#" },
    ],
  },
  {
    links: [
      { text: "联系我们", url: "#" },
      { text: "福建省-马尾区-阳光学院", icon: "/images/address.png" },
      { text: "110-123456789", icon: "/images/phone.png" },
      { text: "www.123.com", icon: "/images/internet.png" },
    ],
  },
]);
</script>

<style>
@import url("https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap");

body {
  font-family: "Noto Sans SC", sans-serif;
}

/* 自定义样式 */
.container {
  max-width: 1400px;
  margin: 0 auto;
  position: relative;
}

/* 品牌名称字体 */
h1 {
  font-family: "Times New Roman", serif;
  letter-spacing: 0.5px;
}

/* 导航菜单项间距 */
nav a {
  letter-spacing: 1px;
}

.product-showcase-container {
  display: flex;
  justify-content: center;
  overflow: hidden;
}

.product-showcase {
  display: flex;
  justify-content: center;
  /* align-items: center; */
  /* gap: 5px; */
  position: relative;
}

.product-image {
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s ease, z-index 0.3s ease;
  border-radius: 4px;
  overflow: hidden;
}

.product-image img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* 中间最大，两侧递减 */
.product-image-1,
.product-image-5 {
  width: 180px;
  height: 220px;
  align-self: center;
  z-index: 1;
}
.product-image-2,
.product-image-4 {
  width: 200px;
  height: 260px;
  align-self: center;
  z-index: 2;
}
.product-image-3 {
  width: 220px;
  height: 300px;
  align-self: flex-start;
  z-index: 3;
}
.product-image:hover {
  transform: translateY(-5px) scale(1.05);
  z-index: 10;
}
.top-1\/2 {
  top: 25%;
}
.right-0 {
  right: -90px;
}
</style>

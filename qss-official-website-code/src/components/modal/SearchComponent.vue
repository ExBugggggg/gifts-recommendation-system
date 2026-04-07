<template>
  <div class="bg-pink-50 border-b border-pink-300 shadow-md pb-2 relative z-10">
    <!-- 搜索区域 -->
    <div class="container mx-auto px-4 pt-4">
      <div class="relative mb-12">
        <div class="max-w-2xl mx-auto relative">
          <input
            type="text"
            v-model="searchQuery"
            placeholder="搜索"
            class="w-full px-4 py-3 pr-24 border-b-2 border-rose-600 focus:border-rose-700 outline-none text-lg bg-transparent"
            @keyup.enter="search"
          />
          <button
            @click="search"
            class="absolute right-0 bottom-2.5 px-6 py-1.5 bg-rose-700 text-white rounded hover:bg-rose-800 transition-colors"
          >
            搜索
          </button>
        </div>
      </div>

      <!-- 热门搜索 -->
      <div class="mb-12">
        <h2 class="text-2xl font-bold mb-8 text-rose-900">热门搜索</h2>
        <div class="grid grid-cols-5 gap-4">
          <div
            v-for="(item, index) in hotItems"
            :key="index"
            class="text-center cursor-pointer hover:opacity-80 transition-opacity"
          >
            <img
              :src="item.image"
              :alt="item.name"
              class="w-40 h-40 object-cover mx-auto shadow-xl rounded-lg"
            />
            <p class="text-sm text-gray-700 mt-3">{{ item.name }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 查看更多按钮 -->
    <div class="text-center mt-4 mb-8">
      <button
        class="text-red-900 border border-red-900 px-6 py-2 rounded-full text-sm hover:bg-red-900 hover:text-white transition-colors"
      >
        探索更多 &gt;
      </button>
    </div>
  </div>
</template>
<script setup>
import { ref } from "vue";
const searchQuery = ref("");
const hotItems = ref([
  {
    name: "戒指JIEZHI",
    image: "/images/ring1.png",
  },
  {
    name: "项链XIANGLIAN",
    image: "/images/ring2.png",
  },
  {
    name: "手链SHOULIAN",
    image: "/images/ring3.png",
  },
  {
    name: "耳饰ERSHI",
    image: "/images/ring4.png",
  },
  {
    name: "最新作品",
    image: "/images/ring5.png",
  },
]);
</script>

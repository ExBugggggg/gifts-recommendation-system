<template>
  <!-- 分类页面内容 -->
  <div class="bg-pink-50 border-b border-pink-300 shadow-md pb-2 relative z-10">
    <!-- 子分类导航 -->
    <div class="container mx-auto pt-4">
      <div class="flex justify-center border-gray-300">
        <router-link
          v-for="(subcat, index) in subcategories"
          :key="index"
          :to="subcat.route"
          class="px-6 py-2 border-b-2 border-black text-sm hover:text-red-900"
          :class="{
            'border-b-2 border-red-900 text-red-900':
              activeSubcategory === index,
          }"
          @click.prevent="activeSubcategory = index"
        >
          {{ subcat.label }}
        </router-link>
        <button class="ml-4 text-gray-500">
          <svg
            xmlns="http://www.w3.org/2000/svg"
            class="h-5 w-5"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="1.5"
              d="M6 18L18 6M6 6l12 12"
            />
          </svg>
        </button>
      </div>
    </div>

    <!-- 产品网格 -->
    <div class="container mx-auto px-4 py-8">
      <div class="grid grid-cols-5 gap-4">
        <div
          v-for="(product, index) in products"
          :key="index"
          class="p-2 rounded-md cursor-pointer"
        >
          <div class="relative">
            <img
              :src="product.image"
              :alt="product.name"
              class="w-40 h-40 object-cover mx-auto shadow-xl"
            />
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

// 子分类
const subcategories = [
  { label: "所有饰品", route: "#" },
  { label: "戒指", route: "#" },
  { label: "手链", route: "#" },
  { label: "项链", route: "#" },
  { label: "耳环", route: "#" },
];
const activeSubcategory = ref(0);

// 产品数据
const products = [
  {
    name: "樱花粉晶耳钉",
    image: "/images/ring1.png",
  },
  {
    name: "花朵项链",
    image: "/images/ring2.png",
  },
  {
    name: "蓝水晶手链",
    image: "/images/ring3.png",
  },
  {
    name: "银杏叶耳环",
    image: "/images/ring4.png",
  },
  {
    name: "玫瑰金戒指",
    image: "/images/ring5.png",
  },
  {
    name: "水滴耳环",
    image: "/images/earring1.png",
  },
  {
    name: "羽毛耳饰",
    image: "/images/earring2.png",
  },
  {
    name: "黑曜石手链",
    image: "/images/earring3.png",
  },
  {
    name: "雪花耳钉",
    image: "/images/earring4.png",
  },
  {
    name: "爱心戒指",
    image: "/images/earring5.png",
  },
];
</script>

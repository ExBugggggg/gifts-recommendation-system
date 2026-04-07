<template>
  <!-- 轮播图区域 -->
  <section class="mb-8">
    <img src="/images/banner.png" class="w-full object-cover" />
  </section>

  <!-- 产品展示区域 -->
  <section class="mb-12">
    <div class="product-showcase-container">
      <div class="product-showcase">
        <div
          v-for="(item, index) in productShowcase"
          :key="index"
          :class="['product-image', `product-image-${index + 1}`]"
        >
          <img :src="item.image" />
        </div>
      </div>
    </div>
  </section>

  <!-- 产品特写展示区域 -->
  <section class="relative max-w-3xl mx-auto mb-12">
    <div class="relative w-full bg-gray-100">
      <img src="/images/bigImg1.jpg" class="w-full h-auto object-cover" />
    </div>
    <div class="absolute right-0 top-1/2">
      <div class="bg-white p-4">
        <img src="/images/bigImg3.png" class="w-48 h-48 object-cover" />
      </div>
    </div>
  </section>

  <!-- 产品详细信息区域 -->
  <section class="mb-12">
    <div class="grid grid-cols-2 gap-4">
      <div class="space-y-4">
        <div
          v-for="(detail, key) in productDetails"
          :key="key"
          class="flex justify-between border-b pb-2"
        >
          <span class="text-gray-500 w-1/3 text-right pr-4">{{ key }}</span>
          <span class="w-2/3">{{ detail }}</span>
        </div>
      </div>
      <div>
        <img src="/images/bigImg2.png" class="w-full h-80 object-cover" />
      </div>
    </div>
  </section>

  <!-- 购物服务区域 -->
  <section class="mb-12">
    <h3 class="text-center text-xl mb-8 relative">
      <span class="px-4 relative z-10">情深声客户服务</span>
    </h3>
    <p class="text-center text-sm text-black-500 mb-8">
      情深声为所有订单提供配套包装服务，并用品牌经典包装盒悉心打包
    </p>

    <!-- 服务项目展示 -->
    <div class="grid grid-cols-3 auto-cols-max gap-4">
      <div
        v-for="(service, index) in services"
        :key="index"
        class="text-center"
      >
        <img
          :src="service.image"
          :alt="service.title"
          class="w-32 h-40 mx-auto"
        />
        <p class="text-center mt-2">{{ service.title }}</p>
      </div>
    </div>

    <!-- 尊享体验区域 -->
    <h3 class="text-center text-xl mt-8 mb-8">尊享体验</h3>
    <div class="grid grid-cols-3 text-center">
      <div
        v-for="(feature, index) in serviceFeatures"
        :key="index"
        class="flex flex-col items-center"
      >
        <div
          class="w-20 h-20 mx-auto mb-4 flex items-center justify-center cursor-pointer"
          @click="showPopup(feature.type)"
        >
          <img :src="feature.icon" :alt="feature.title" class="h-12 w-12" />
        </div>
        <p>{{ feature.title }}</p>
      </div>
    </div>
  </section>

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
</template>

<script setup>
import { ref, reactive } from "vue";

// 产品展示数据
const productShowcase = reactive([
  { id: 1, name: "精致戒指", image: "/images/display1.png", alt: "戒指展示" },
  { id: 2, name: "优雅项链", image: "/images/display2.png", alt: "项链展示" },
  {
    id: 3,
    name: "奢华项链套装",
    image: "/images/display3.png",
    alt: "项链套装展示",
  },
  { id: 4, name: "精美耳饰", image: "/images/display4.png", alt: "耳饰展示" },
  { id: 5, name: "时尚手镯", image: "/images/display5.png", alt: "手镯展示" },
]);

// 产品详细信息数据
const productDetails = reactive({
  品牌: "YINCHIE",
  名称: "三生有幸 项链",
  颜色: "镀玫瑰金色/ 银白色",
  货号: "TL5012",
  链长: "40+5cm",
  材质: "S999银、母贝",
  尺寸: "吊坠约1.3x1.62cm",
});

// 服务
const services = reactive([
  { title: "顾问服务", image: "/images/service1.png" },
  { title: "个性化礼盒", image: "/images/service2.png" },
  { title: "个性化定制", image: "/images/service3.png" },
]);

// 在script setup部分添加弹窗相关的代码
const isPopupVisible = ref(false);
const currentPopupType = ref(null);

const showPopup = (type) => {
  currentPopupType.value = type;
  isPopupVisible.value = true;
};

const closePopup = () => {
  isPopupVisible.value = false;
  currentPopupType.value = null;
};

// 修改serviceFeatures数组，添加type属性
const serviceFeatures = reactive([
  {
    title: "免费配送和退货",
    icon: "/images/icon1.png",
    type: "delivery",
  },
  {
    title: "情深声品质保证服务",
    icon: "/images/icon2.png",
    type: "service",
  },
  {
    title: "预约到访",
    icon: "/images/icon3.png",
    type: "appointment",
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

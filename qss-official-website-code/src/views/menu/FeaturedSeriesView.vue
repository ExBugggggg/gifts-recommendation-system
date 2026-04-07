<template>
  <!-- 主要内容 -->
  <main>
    <!-- 品牌介绍区域 -->
    <section class="py-16">
      <div class="container mx-auto px-4">
        <div class="flex flex-col md:flex-row items-center">
          <div class="md:w-1/2 pl-48">
            <h1 class="text-4xl font-light text-black-800 mb-2">
              Loving Voice
            </h1>
            <p class="text-gray-700 mb-4">以精美银饰和创新NFC技术</p>
            <p class="text-gray-700 mb-6">
              打造独特的浪漫体验，让每件作品讲述动人故事
            </p>
            <button
              class="bg-red-700 text-white px-8 py-2 rounded mt-16"
              @click="showPopup('explore')"
            >
              探索更多
            </button>
          </div>
          <div class="w-1/2 flex justify-center">
            <div class="relative w-96">
              <!-- 图片容器 -->
              <div
                class="relative w-full aspect-square overflow-hidden shadow-lg"
                style="border-radius: 25% 10% 25% 10%"
              >
                <img
                  src="/images/banner3.png"
                  class="absolute inset-0 w-full h-full object-cover object-center"
                />

                <!-- 底部文字 -->
                <div class="absolute bottom-5 left-0 w-full px-5 text-black">
                  我们的工艺团队专注于银饰的设计与制作，结合现代技术，呈现出令人惊叹的艺术作品。
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 创新体验区域 -->
    <section>
      <div class="container mx-auto px-4">
        <h2 class="text-3xl text-center mb-4">创新的银饰体验</h2>
        <p class="text-gray-600 text-center mb-12">
          体验结合NFC技术的银饰，为您带来前所未有的浪漫乐趣与便捷。
        </p>
        <div class="grid grid-cols-4 px-32">
          <div v-for="(item, index) in plays" :key="index" class="text-center">
            <img
              :src="item.image"
              class="w-48 h-48 mx-auto"
              style="box-shadow: 4px 4px 10px rgba(0, 0, 0, 0.2)"
            />
          </div>
        </div>
      </div>
    </section>

    <!-- 产品系列轮播 -->
    <section class="pt-16">
      <div class="container mx-auto px-4">
        <div class="product-carousel-container">
          <!-- 左箭头 -->
          <button
            class="carousel-arrow carousel-prev"
            @click="prevSlide"
            aria-label="Previous slide"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              class="h-6 w-6"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M15 19l-7-7 7-7"
              />
            </svg>
          </button>

          <div class="product-carousel-wrapper">
            <div
              class="product-carousel-track"
              :style="{
                transform: `translateX(-${currentSlide * slideWidth}px)`,
              }"
            >
              <div
                v-for="(product, index) in productSlides"
                :key="index"
                class="product-carousel-slide"
              >
                <div class="product-card">
                  <div class="product-image">
                    <img
                      :src="product.image"
                      class="w-full h-full object-cover"
                    />
                  </div>
                </div>
              </div>
            </div>
          </div>
          <!-- 右箭头 -->
          <button
            class="carousel-arrow carousel-next"
            @click="nextSlide"
            aria-label="Next slide"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              class="h-6 w-6"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M9 5l7 7-7 7"
              />
            </svg>
          </button>
        </div>
      </div>
    </section>
    <section class="mb-8 px-48">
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

    <!-- 弹窗组件 -->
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
  </main>
</template>

<script setup>
import { ref, reactive, onMounted, onBeforeUnmount } from "vue";

// 导航菜单
const navItems = [
  { label: "分类", route: "/category" },
  { label: "主打系列", route: "/featured-series" },
  { label: "订婚系列", route: "/engagement-series" },
  { label: "特别定制服务", route: "/custom-service" },
  { label: "关于我们", route: "/about" },
];
const activeNavItem = ref(1); // 默认选中"主打系列"

const plays = reactive([
  { image: "/images/play1.png" },
  { image: "/images/play2.png" },
  { image: "/images/play3.png" },
  { image: "/images/play4.png" },
]);

// 产品轮播数据
const productSlides = reactive([
  {
    image: "/images/slider1.png",
  },
  {
    image: "/images/slider2.png",
  },
  {
    image: "/images/slider3.png",
  },
  {
    image: "/images/slider4.png",
  },
  {
    image: "/images/slider5.png",
  },
  {
    image: "/images/slider1.png",
  },
  {
    image: "/images/slider2.png",
  },
  {
    image: "/images/slider3.png",
  },
]);

// 轮播图控制
const currentSlide = ref(0);
const slideWidth = ref(300); // 每个滑块的宽度，包括间距
const visibleSlides = ref(3); // 一次显示3个滑块
const totalSlides = productSlides.length;

const nextSlide = () => {
  if (currentSlide.value < totalSlides - visibleSlides.value) {
    currentSlide.value++;
  } else {
    currentSlide.value = 0; // 循环到开始
  }
};

const prevSlide = () => {
  if (currentSlide.value > 0) {
    currentSlide.value--;
  } else {
    currentSlide.value = totalSlides - visibleSlides.value; // 循环到结尾
  }
};

// 自动轮播
let autoplayInterval;

const startAutoplay = () => {
  autoplayInterval = setInterval(() => {
    nextSlide();
  }, 3000);
};

const stopAutoplay = () => {
  clearInterval(autoplayInterval);
};

onMounted(() => {
  startAutoplay();

  // 响应式调整可见滑块数量
  const handleResize = () => {
    if (window.innerWidth < 768) {
      visibleSlides.value = 1;
    } else if (window.innerWidth < 1024) {
      visibleSlides.value = 2;
    } else {
      visibleSlides.value = 4;
    }
  };

  window.addEventListener("resize", handleResize);
  handleResize(); // 初始调用

  return () => {
    window.removeEventListener("resize", handleResize);
  };
});

onBeforeUnmount(() => {
  stopAutoplay();
});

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

// 页脚
const footerSections = reactive([
  {
    links: [
      { text: "常见问题", url: "#" },
      { text: "服务", url: "#" },
      { text: "关于情深声", url: "#" },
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

/* 展示柜样式 */
.showcase-container {
  position: relative;
  width: 100%;
  max-width: 500px;
  margin: 0 auto;
}

.showcase {
  position: relative;
  width: 100%;
  height: 400px;
  background-color: #e6f2f5;
  border-radius: 20px;
  padding: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.showcase-logo {
  position: absolute;
  top: 30px;
  left: 0;
  width: 100%;
  text-align: center;
  font-size: 24px;
  font-weight: 500;
  color: white;
  z-index: 2;
}

.showcase-image {
  position: absolute;
  top: 70px;
  left: 50%;
  transform: translateX(-50%);
  width: 60%;
  height: 200px;
  border: 5px solid white;
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
  z-index: 1;
}

.showcase-text {
  position: absolute;
  bottom: 30px;
  left: 0;
  width: 100%;
  padding: 0 20px;
  text-align: center;
  font-size: 12px;
  color: #333;
  z-index: 2;
}

/* 特性卡片样式 */
.feature-card {
  background-color: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
  text-align: center;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
}

/* 产品轮播样式 */
.product-carousel-container {
  position: relative;
  width: 100%;
  padding: 0 40px;
}

.product-carousel-wrapper {
  width: 100%;
  overflow: hidden;
}

.product-carousel-track {
  display: flex;
  transition: transform 0.5s ease;
}

.product-carousel-slide {
  flex: 0 0 auto;
  width: 280px;
  margin-right: 20px;
}

.product-card {
  position: relative;
  height: 400px;
  overflow: hidden;
  border-radius: 8px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s ease;
}

.product-card:hover {
  transform: translateY(-5px);
}

.product-image {
  width: 100%;
  height: 100%;
  position: relative;
}

.carousel-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 40px;
  height: 40px;
  background-color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  z-index: 10;
  cursor: pointer;
  border: none;
}

.carousel-prev {
  left: 0;
}

.carousel-next {
  right: 0;
}

/* 响应式调整 */
@media (max-width: 768px) {
  .showcase {
    height: 350px;
  }

  .showcase-image {
    width: 80%;
  }

  .product-carousel-slide {
    width: 100%;
  }

  .carousel-arrow {
    width: 30px;
    height: 30px;
  }
}
</style>

<!--特别定制服务页面-->
<template>
  <h1 class="text-3xl font-bold text-center mb-12 mt-12">精致设计，独特体验</h1>

  <div class="max-w-4xl mx-auto mb-12">
    <p class="text-lg text-gray-700 leading-relaxed mb-8">
      通过NFC技术，实现银饰与智能设备的无缝连接。根据您的需求，打造独一无二的银饰作品。
      项链、手链和戒指可镶嵌、压印或蚀刻字母组合、日期或寄语，以纪念特殊时刻打造终生难忘的回忆。
    </p>
  </div>

  <!-- 服务展示区域 -->
  <div class="max-w-6xl mx-auto mb-16 flex gap-12">
    <!-- 左侧图片 -->
    <div class="w-1/2">
      <img
        src="../../assets/Image/dingzhi.png"
        alt="定制服务"
        class="w-full h-full object-cover rounded-lg shadow-lg"
      />
    </div>

    <!-- 右侧内容 -->
    <div class="w-1/2 space-y-8">
      <!-- 智能互动模块 -->
      <div class="bg-pink-50 p-8 rounded-lg">
        <h3 class="text-2xl font-semibold mb-4">智能互动</h3>
        <p class="text-gray-700 text-lg leading-relaxed">
          通过NFC技术，实现与银饰的智能互动体验科技与艺术的融合。让每一件银饰不仅是装饰品，更是智能时代的个性化载体。您可以通过智能设备与银饰进行互动，记录特别时刻，分享美好故事。
        </p>
      </div>

      <!-- 个性定制模块 -->
      <div class="bg-pink-50 p-8 rounded-lg">
        <h3 class="text-2xl font-semibold mb-4">个性定制</h3>
        <p class="text-gray-700 text-lg leading-relaxed">
          提供个性化定制服务，打造专属于您的银饰作品。我们的专业设计师团队将根据您的想法和需求，为您量身定制独一无二的作品。从款式选择到细节雕刻，每一步都充分体现您的个性与品味。
        </p>
      </div>
    </div>
  </div>

  <div class="text-center mb-16">
    <h2 class="text-2xl font-bold mb-8">定制流程</h2>
    <div class="flex justify-center items-center space-x-8">
      <div class="text-center">
        <div
          class="w-16 h-16 bg-black text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4"
        >
          1
        </div>
        <p class="font-semibold">选择款式</p>
      </div>
      <div class="w-24 h-0.5 bg-gray-300"></div>
      <div class="text-center">
        <div
          class="w-16 h-16 bg-black text-white rounded-full flex items-center justify-center text-2xl font-bold mb-4"
        >
          2
        </div>
        <p class="font-semibold">自定义内容</p>
      </div>
    </div>
  </div>

  <div class="text-center mb-16">
    <button
      @click="showPopup('custom')"
      class="px-8 py-3 bg-black text-white rounded-lg hover:bg-gray-800 transition-colors mb-12"
    >
      前往定制
    </button>

    <!-- 服务图标区域 -->
    <div class="grid grid-cols-3 gap-8 text-center max-w-4xl mx-auto">
      <div class="flex flex-col items-center">
        <div
          class="w-20 h-20 mx-auto mb-4 flex items-center justify-center cursor-pointer"
          @click="showPopup('delivery')"
        >
          <img
            :src="serviceFeatures[0].icon"
            :alt="serviceFeatures[0].title"
            class="h-12 w-12"
          />
        </div>
        <h3 class="font-semibold mb-2">{{ serviceFeatures[0].title }}</h3>
        <p class="text-gray-600">全国范围内免费配送</p>
      </div>
      <div class="flex flex-col items-center">
        <div
          class="w-20 h-20 mx-auto mb-4 flex items-center justify-center cursor-pointer"
          @click="showPopup('service')"
        >
          <img
            :src="serviceFeatures[1].icon"
            :alt="serviceFeatures[1].title"
            class="h-12 w-12"
          />
        </div>
        <h3 class="font-semibold mb-2">{{ serviceFeatures[1].title }}</h3>
        <p class="text-gray-600">专业客服团队</p>
      </div>
      <div class="flex flex-col items-center">
        <div
          class="w-20 h-20 mx-auto mb-4 flex items-center justify-center cursor-pointer"
          @click="showPopup('appointment')"
        >
          <img
            :src="serviceFeatures[2].icon"
            :alt="serviceFeatures[2].title"
            class="h-12 w-12"
          />
        </div>
        <h3 class="font-semibold mb-2">{{ serviceFeatures[2].title }}</h3>
        <p class="text-gray-600">线下体验NFC银饰魅力</p>
      </div>
    </div>
  </div>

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
</template>

<script setup>
import { reactive } from "vue";

// 服务特点
const serviceFeatures = reactive([
  {
    title: "免费配送和退货",
    icon: "/images/icon1.png",
  },
  {
    title: "情深声品质保证服务",
    icon: "/images/icon2.png",
  },
  {
    title: "预约到访",
    icon: "/images/icon3.png",
  },
]);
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

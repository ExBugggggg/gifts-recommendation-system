<!--购物袋页面-->
<template>
  <h1 class="text-3xl font-bold mb-8">购物袋</h1>

  <div class="bg-white p-6 rounded-lg shadow">
    <div class="text-center py-16">
      <h2 class="text-xl text-gray-600 mb-6">您的购物袋是空的</h2>
      <router-link
        :to="{ name: 'home' }"
        class="inline-block px-8 py-3 border border-black text-black hover:bg-black hover:text-white transition-colors"
      >
        继续购物
      </router-link>
    </div>
  </div>

  <!-- 相关推荐 -->
  <div class="mt-12 mb-6">
    <h2 class="text-2xl font-bold mb-6">相关推荐</h2>
    <div class="grid grid-cols-4 gap-6">
      <div class="text-center">
        <div class="aspect-square w-full mb-4 overflow-hidden">
          <img
            src="../../assets/Image/earring3.png"
            alt="耳环小古运"
            class="w-full h-full object-cover"
          />
        </div>
        <h3 class="text-lg mb-2">耳环小古运</h3>
        <p class="text-gray-600">¥ 12776.00</p>
      </div>
      <div class="text-center">
        <div class="aspect-square w-full mb-4 overflow-hidden">
          <img
            src="../../assets/Image/earring2.png"
            alt="耳环银皇小鹿"
            class="w-full h-full object-cover"
          />
        </div>
        <h3 class="text-lg mb-2">耳环银皇小鹿</h3>
        <p class="text-gray-600">¥ 763.00</p>
      </div>
      <div class="text-center">
        <div class="aspect-square w-full mb-4 overflow-hidden">
          <img
            src="../../assets/Image/bracelet2.png"
            alt="手链星星你好"
            class="w-full h-full object-cover"
          />
        </div>
        <h3 class="text-lg mb-2">手链星星你好</h3>
        <p class="text-gray-600">¥ 12738.00</p>
      </div>
      <div class="text-center">
        <div class="aspect-square w-full mb-4 overflow-hidden">
          <img
            src="../../assets/Image/ring4.png"
            alt="旋链海洋之心"
            class="w-full h-full object-cover"
          />
        </div>
        <h3 class="text-lg mb-2">旋链海洋之心</h3>
        <p class="text-gray-600">¥ 389.00</p>
      </div>
    </div>
  </div>
</template>

<script setup></script>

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

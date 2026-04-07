<!--关于我们页面-->
<template>
  <h1 class="text-3xl font-bold text-center mb-12 mt-12">关于情深声</h1>

  <!-- 公司介绍 -->
  <div class="max-w-4xl mx-auto mb-16">
    <p class="text-lg text-gray-700 leading-relaxed mb-8">
      银千是是一个主张原创设计的时尚银饰品牌，主要服务于年轻一族，以"打造时尚潮流银饰"为品牌定位，目在将首饰比为有生命、有温度的信物，并把这份温度传递给打动的人。专注"有爱，有礼，有幸福"的品牌理念，力求让每次品牌探索都能从零重开，以幸福结束，为客户提供真饰品，实现爱与美的合时传递。
    </p>
    <div class="grid grid-cols-2 gap-8">
      <img
        src="../../assets/Image/yinchie.png"
        alt="店铺展示"
        class="w-full h-64 object-cover rounded-lg shadow-lg"
      />
      <img
        src="../../assets/Image/jiang.png"
        alt="荣誉证书"
        class="w-full h-64 object-cover rounded-lg shadow-lg"
      />
    </div>
    <p class="text-lg text-gray-700 leading-relaxed mt-8">
      公司自成立以来，一直秉承"科技引领时尚，创新铸就辉煌"的企业理念，不断探索和研究如何将NFC技术与银饰品完美结合。通过多年的技术积累和研发创新，情深声已经成功推出了多款具有NFC功能的银饰品深受消费者的喜爱和好评。
    </p>
  </div>

  <!-- 团队介绍 -->
  <div class="max-w-6xl mx-auto mb-16">
    <h2 class="text-2xl font-bold text-center mb-8">我们的团队</h2>
    <p class="text-center text-lg text-gray-700 mb-12">
      一群充满激情与创造力的设计师，共同追求银饰艺术的巅峰。
    </p>
    <div class="grid grid-cols-3 gap-8">
      <div class="text-center">
        <img
          src="../../assets/Image/designer.png"
          alt="设计师"
          class="w-full h-80 object-cover rounded-lg shadow-lg mb-4"
        />
        <h3 class="text-xl font-semibold">设计师</h3>
      </div>
      <div class="text-center">
        <img
          src="../../assets/Image/designer2.png"
          alt="制作师"
          class="w-full h-80 object-cover rounded-lg shadow-lg mb-4"
        />
        <h3 class="text-xl font-semibold">制作师</h3>
      </div>
      <div class="text-center">
        <img
          src="../../assets/Image/designer3.png"
          alt="质检师"
          class="w-full h-80 object-cover rounded-lg shadow-lg mb-4"
        />
        <h3 class="text-xl font-semibold">质检师</h3>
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

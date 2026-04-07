<template>

      <!-- banner区域 -->
      <section class="mb-8">
        <img
            src="/images/banner2.png"
            class="w-full h-full object-cover"
        >
      </section>

      <!-- 产品系列展示 - 金色系列 -->
      <section class="mb-12 px-12">
        <div class="flex flex-row items-center">
          <div class="w-1/2">
            <h2 class="text-xl font-medium mb-2">牵手一生，陪你走过世界</h2>
            <p class="text-sm text-gray-600 mb-4">重要的不是去哪，重要的是与你一起出发</p>
            <router-link
                to="#"
                class="inline-block bg-navy-blue text-white py-2 rounded-lg w-[200px] text-center"
                @click.prevent="showPopup('explore')">
              立即探索
            </router-link>
          </div>
          <div class="w-1/2">
            <img
                src="/images/gold-rings.png"
                class="rounded-lg overflow-hidden shadow-md"
            >
          </div>
        </div>
      </section>

      <!-- 产品系列展示 - 银色系列 -->
      <section class="mb-12 px-12">
        <div class="flex items-center justify-between">
          <div class="w-1/2">
            <img
                src="/images/silver-necklace.png"
                class="rounded-lg overflow-hidden shadow-md"
            >
          </div>
          <div>
            <h2 class="text-xl font-medium mb-2">牵手一生，陪你走过世界</h2>
            <p class="text-sm text-gray-600 mb-4">重要的不是去哪，重要的是与你一起出发</p>
            <router-link
                to="#"
                class="inline-block bg-navy-blue text-white py-2 rounded-lg w-[200px] text-center"
                @click.prevent="showPopup('explore')">
              立即探索
            </router-link>
          </div>
        </div>
      </section>

      <!-- 其他系列 -->
      <section class="mb-12">
        <h2 class="text-center text-2xl font-light mb-8 relative">
          <span class="relative z-10 bg-white px-2">其他系列</span>
          <div class="absolute w-full h-px bg-black top-[50%] px-8"></div>
        </h2>

        <div class="grid grid-cols-3 gap-4 px-16">
          <div v-for="(item, index) in otherSeries" :key="index" class="text-center">
            <img
                :src="item.image"
                class="w-60 h-50 mx-auto"
                style="box-shadow: 4px 4px 10px rgba(0, 0, 0, 0.2);">
            <p class="text-center mt-2">{{ item.title }}</p>
          </div>
        </div>

        <h3 class="text-center text-xl mt-8 mb-8">尊享体验</h3>
        <div class="grid grid-cols-3 text-center">
          <div v-for="(feature, index) in serviceFeatures" :key="index" class="flex flex-col items-center">
            <div class="w-20 h-20 mx-auto mb-4 flex items-center justify-center cursor-pointer" @click="showPopup(feature.type)">
              <img :src="feature.icon" :alt="feature.title" class="h-12 w-12" />
            </div>
            <p>{{ feature.title }}</p>
          </div>
        </div>
      </section>

      <!-- 弹窗组件 -->
      <div v-if="isPopupVisible" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
        <div class="bg-white rounded-lg p-8 max-w-md w-full mx-4">
          <div class="text-center">
            <h3 class="text-xl font-semibold mb-4">温馨提示</h3>
            <p class="text-gray-600 mb-6">该功能暂未开放，敬请期待！</p>
            <button @click="closePopup" class="bg-black text-white px-6 py-2 rounded-lg hover:bg-gray-800 transition-colors">
              确定
            </button>
          </div>
        </div>
      </div>



    <!-- 页脚 -->
<!--    <footer class="border-t border-gray-200 pt-8 pb-4">-->
<!--      <div class="container mx-auto px-4">-->
<!--        <div class="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">-->
<!--          <div v-for="(section, index) in footerSections" :key="index">-->
<!--            <ul class="space-y-2 text-sm text-gray-600">-->
<!--              <li v-for="(link, linkIndex) in section.links" :key="linkIndex">-->
<!--                <a v-if="link.url" href="#" class="hover:text-red-600">{{ link.text }}</a>-->
<!--                <div v-else class="flex items-center">-->
<!--                  <img :src="link.icon" class="h-6 w-6 mr-2" />-->
<!--                  <span>{{ link.text }}</span>-->
<!--                </div>-->
<!--              </li>-->
<!--            </ul>-->
<!--          </div>-->
<!--        </div>-->

<!--        <div class="text-center text-xs text-gray-500 pt-4 border-t border-gray-200">-->
<!--          <p>©情深声股份有限公司版权所有法律声明及隐私权政策·知识产权新ICP备 05003017号新公网安备：65010402001003号</p>-->
<!--        </div>-->
<!--      </div>-->
<!--    </footer>-->
<!--  </div>-->
</template>

<script setup>
import { ref, reactive } from 'vue';

// 导航菜单
const navItems = [
  { label: '分类', route: '/category' },
  { label: '主打系列', route: '/featured-series' },
  { label: '订婚系列', route: '/engagement-series' },
  { label: '特别定制服务', route: '/custom-service' },
  { label: '关于我们', route: '/about' }
];
const activeNavItem = ref(2); // 默认选中"订婚系列"

const otherSeries = reactive([
  { title: '梦幻之境系列', image: '/images/otherSeries1.png' },
  { title: '粉色梦境系列', image: '/images/otherSeries2.png' },
  { title: '国潮系列', image: '/images/otherSeries3.png' }
]);

// 交互方法
const toggleCart = () => {
  console.log('Toggle cart');
};

const toggleUserMenu = () => {
  console.log('Toggle user menu');
};

const toggleWishlist = () => {
  console.log('Toggle wishlist');
};

// 页脚
const footerSections = reactive([
  {
    links: [
      { text: '常见问题', url: '#' },
      { text: '服务', url: '#' },
      { text: '关于情深声', url: '#' }
    ]
  },
  {
    links: [
      { text: '查找店铺', url: '#' },
      { text: '法律条款', url: '#' }
    ]
  },
  {
    links: [
      { text: '社交网络', url: '#' },
      { text: '小红书', url: '#' },
      { text: '微信', url: '#' },
      { text: '微博', url: '#' }
    ]
  },
  {
    links: [
      { text: '联系我们', url: '#' },
      { text: '福建省-马尾区-阳光学院', icon: '/images/address.png' },
      { text: '110-123456789', icon: '/images/phone.png' },
      { text: 'www.123.com', icon: '/images/internet.png' }
    ]
  }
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
    title: '免费配送和退货',
    icon: '/images/icon1.png',
    type: 'delivery'
  },
  {
    title: '情深声品质保证服务',
    icon: '/images/icon2.png',
    type: 'service'
  },
  {
    title: '预约到访',
    icon: '/images/icon3.png',
    type: 'appointment'
  }
]);
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&display=swap');

body {
  font-family: 'Noto Sans SC', sans-serif;
}

/* 自定义样式 */
.container {
  max-width: 1400px;
  margin: 0 auto;
  position: relative;
}

/* 品牌名称字体 */
h1 {
  font-family: 'Times New Roman', serif;
  letter-spacing: 0.5px;
}

/* 导航菜单项间距 */
nav a {
  letter-spacing: 1px;
}

.bg-navy-blue {
  background-color: #1a2f4b;
  background-image: linear-gradient(135deg, #1a2f4b 0%, #2c4c6e 100%);
}

/* 装饰元素 */
.decoration-dots {
  position: absolute;
  width: 100%;
  height: 100%;
  background-image: radial-gradient(circle, #ffcc00 2px, transparent 2px);
  background-size: 30px 30px;
  opacity: 0.3;
  pointer-events: none;
}

.decoration-wave {
  position: absolute;
  width: 100%;
  height: 100%;
  background-image: url('/images/wave-pattern.svg');
  background-size: cover;
  opacity: 0.1;
  pointer-events: none;
}

/* 按钮样式 */
.rounded-sm {
  border-radius: 0.125rem;
}

/* 响应式调整 */
@media (max-width: 768px) {
  .hexagon {
    width: 90%;
    height: 300px;
  }

  .hexagon-container {
    height: 300px;
  }
}
</style>
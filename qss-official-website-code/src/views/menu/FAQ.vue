<template>
  <div class="bg-white">
    <!-- 顶部导航栏 -->
    <header class="mt-2">
      <div class="container mx-auto px-4 flex items-center justify-between">
        <!-- 左侧图标 -->
        <div class="flex items-center space-x-4">
          <!-- 搜索框 -->
          <div class="relative flex items-center">
            <router-link to="/search"  class="border border-gray-300 rounded-full flex items-center px-2 py-1 w-24">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
              </svg>
              <span class="text-xs text-gray-400 ml-1">搜索</span>
            </router-link>
          </div>
          <!-- 位置图标 -->
          <div class="w-6 h-6 rounded-full border border-gray-300 flex items-center justify-center">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-3.5 w-3.5 text-gray-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
            </svg>
          </div>
          <!-- 客服图标 -->
          <div class="w-6 h-6 rounded-full border border-gray-300 flex items-center justify-center">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-3.5 w-3.5 text-gray-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 5.636l-3.536 3.536m0 5.656l3.536 3.536M9.172 9.172L5.636 5.636m3.536 9.192l-3.536 3.536M21 12a9 9 0 11-18 0 9 9 0 0118 0zm-5 0a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
          </div>
        </div>

        <!-- 右侧图标 -->
        <div class="flex items-center space-x-4">
          <!-- 用户图标 -->
          <router-link to="/account" class="text-gray-500" @click="toggleUserMenu">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
            </svg>
          </router-link>
          <!-- 收藏图标 -->
          <button class="text-gray-500" @click="toggleWishlist">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
            </svg>
          </button>
          <!-- 购物袋图标 -->
          <router-link to="/cart" class="text-gray-500" @click="toggleCart">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z" />
            </svg>
          </router-link>
        </div>
      </div>

      <!-- 中间品牌名称 -->
      <router-link to="/lovinghome" class="text-center">
        <h1 class="text-4xl font-light text-black-800">Loving Voice</h1>
      </router-link>

      <!-- 导航菜单 -->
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

    <!-- 主要内容 -->
    <main class="container mx-auto px-4 py-8">
      <h2 class="text-2xl font-semibold mb-8 text-center">常见问题</h2>
      
      <!-- FAQ内容区域 -->
      <div class="max-w-3xl mx-auto">
        <div v-for="(faq, index) in faqs" :key="index" class="mb-6">
          <h3 class="text-lg font-medium mb-2">{{ faq.question }}</h3>
          <p class="text-gray-600">{{ faq.answer }}</p>
        </div>
      </div>
    </main>

    <!-- 页脚 -->
    <footer class="border-t border-gray pt-8 pb-4">
      <div class="container mx-auto px-4">
        <div class="grid grid-cols-4 gap-8 mb-8">
          <div v-for="(section, index) in footerSections" :key="index">
            <ul class="space-y-2 text-sm text-black-600">
              <li v-for="(link, linkIndex) in section.links" :key="linkIndex">
                <a v-if="link.url" href="#" class="hover:text-red-600">{{ link.text }}</a>
                <div v-else class="flex items-center">
                  <img :src="link.icon" class="h-6 w-6 mr-2" />
                  <span>{{ link.text }}</span>
                </div>
              </li>
            </ul>
          </div>
        </div>

        <div class="text-center text-xs text-gray-500 pt-4 border-t border-black-800">
          <p>©情深声股份有限公司版权所有法律声明及隐私权政策·知识产权新ICP备 05003017号新公网安备：65010402001003号</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';

// 导航菜单
const navItems = [
  { label: '分类', route: '/category' },
  { label: '主打系列', route: '/featured-series' },
  { label: '订婚系列', route: '/subscription-series' },
  { label: '特别定制服务', route: '/custom-service' },
  { label: '关于我们', route: '/about' }
];
const activeNavItem = ref(0);

// FAQ数据
const faqs = reactive([
  {
    question: '如何查询订单状态？',
    answer: '您可以通过登录您的账户，在"我的订单"页面查看所有订单的状态。'
  },
  {
    question: '退换货政策是什么？',
    answer: '我们提供7天无理由退换货服务，商品需保持原包装完好，不影响二次销售。'
  },
  {
    question: '如何联系客服？',
    answer: '您可以通过网站上的在线客服、客服电话或发送邮件至support@lovingvoice.com联系我们。'
  },
  {
    question: '支付方式有哪些？',
    answer: '我们支持支付宝、微信支付、银联等多种支付方式。'
  },
  {
    question: '商品是否支持定制？',
    answer: '部分商品支持定制服务，您可以在商品详情页查看是否支持定制，或联系客服咨询。'
  }
]);

// 页脚数据
const footerSections = reactive([
  {
    links: [
      { text: '常见问题', url: '/faq' },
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

// 购物车相关方法
const toggleCart = () => {
  console.log('Toggle cart');
};

const toggleUserMenu = () => {
  console.log('Toggle user menu');
};

const toggleWishlist = () => {
  console.log('Toggle wishlist');
};
</script>

<style scoped>
/* 可以添加自定义样式 */
</style> 
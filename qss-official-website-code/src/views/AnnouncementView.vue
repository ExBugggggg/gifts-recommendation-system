# 创建新的公告页面
<template>
  <div class="bg-white">
    <!-- 顶部导航栏 -->
    <header class="flex justify-between items-center p-4 border-b">
      <div class="flex items-center space-x-4">
        <button class="flex items-center px-3 py-1 border rounded-full text-gray-600 hover:bg-gray-100">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
          </svg>
          <span class="text-sm">搜索</span>
        </button>
        <router-link to="/lovinghome" class="brand-text">Loving Voice</router-link>
      </div>
      <div class="flex items-center">
        <nav class="space-x-4 mr-8">
          <router-link to="/category" class="text-gray-600">分类</router-link>
          <router-link to="/featured-series" class="text-gray-600">主打系列</router-link>
          <a href="#" class="text-gray-600">礼包</a>
          <router-link to="/custom-service" class="text-gray-600">特别定制服务</router-link>
          <router-link to="/about" class="text-gray-600">关于我们</router-link>
        </nav>
        <div class="flex items-center space-x-4">
          <a href="#" class="text-gray-600">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
            </svg>
          </a>
          <router-link to="/account" class="text-gray-600">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
            </svg>
          </router-link>
          <router-link to="/cart" class="text-gray-600">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 11V7a4 4 0 00-8 0v4M5 9h14l1 12H4L5 9z" />
            </svg>
          </router-link>
        </div>
      </div>
    </header>

    <!-- 主要内容区域 -->
    <main class="container mx-auto px-4 py-8">
      <div class="max-w-4xl mx-auto">
        <h1 class="text-3xl font-bold mb-8">公告中心</h1>
        
        <!-- 公告列表 -->
        <div class="space-y-6">
          <div v-for="(announcement, index) in announcements" :key="index" 
               class="bg-white p-6 rounded-lg shadow-sm border hover:shadow-md transition-shadow cursor-pointer">
            <div class="flex justify-between items-start mb-4">
              <h2 class="text-xl font-semibold">{{ announcement.title }}</h2>
              <span class="text-sm text-gray-500">{{ announcement.date }}</span>
            </div>
            <p class="text-gray-600 mb-4">{{ announcement.content }}</p>
            <div class="flex justify-between items-center text-sm text-gray-500">
              <span>发布人: {{ announcement.author }}</span>
              <span>阅读量: {{ announcement.views }}</span>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- 页脚 -->
    <footer class="p-4 border-t">
      <div class="flex justify-between">
        <div>
          <a href="#" class="block mb-2">常见问题</a>
          <a href="#" class="block mb-2">服务</a>
          <router-link to="/about" class="block mb-2">关于情深声</router-link>
        </div>
        <div>
          <a href="#" class="block mb-2">益投店铺</a>
          <a href="#" class="block mb-2">法律条款</a>
          <router-link to="/announcement" class="block mb-2">公告</router-link>
        </div>
        <div>
          <a href="#" class="block mb-2">社交网络</a>
          <a href="#" class="block mb-2">小红书</a>
          <a href="#" class="block mb-2">微信</a>
          <a href="#" class="block mb-2">微博</a>
        </div>
        <div>
          <p>联系我们</p>
          <p>福建省马尾区-阳光学院</p>
          <p>110-123456789</p>
          <p>www.110.com</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'AnnouncementView',
  data() {
    return {
      announcements: [
        {
          title: '情深声银饰品牌升级公告',
          date: '2024-03-20',
          content: '亲爱的用户，我们很高兴地通知您，情深声银饰品牌将进行全面升级。新的品牌形象将带来更优质的产品和服务体验。',
          author: '情深声运营团队',
          views: 1234
        },
        {
          title: '2024春季新品发布预告',
          date: '2024-03-15',
          content: '春暖花开，万物复苏。情深声2024春季新品系列即将发布，敬请期待！',
          author: '产品部',
          views: 986
        },
        {
          title: 'NFC智能银饰使用指南',
          date: '2024-03-10',
          content: '为了帮助您更好地体验NFC智能银饰的功能，我们特别准备了详细的使用指南。',
          author: '客服中心',
          views: 2156
        },
        {
          title: '情人节特别活动公告',
          date: '2024-02-14',
          content: '2024情人节期间，全场商品享受优惠，同时推出限定款情侣银饰系列。',
          author: '营销部',
          views: 3421
        }
      ]
    }
  }
}
</script>

<style scoped>
@import '../assets/css/main.css';
</style> 
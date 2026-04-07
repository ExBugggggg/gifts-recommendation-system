<script setup>

</script>

<template>
  <div class="w-3/4">
    <div class="bg-white p-6 rounded-lg shadow">
      <h2 class="text-xl font-semibold mb-6">最近订单</h2>
      <div class="text-center py-8 text-gray-500">
        <p>您还没有相关的订单信息</p>
        <router-link :to="{ name : 'home' }" class="mt-4 px-6 py-2 border border-black text-black hover:bg-black hover:text-white transition-colors inline-block">
          去首页逛逛
        </router-link>
      </div>
    </div>
  </div>
</template>

<style scoped>

</style>
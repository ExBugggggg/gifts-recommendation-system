<script setup>

</script>

<template>
  <div class="w-3/4">
    <div class="bg-white p-6 rounded-lg shadow">
      <h2 class="text-xl font-semibold mb-6">配送地址</h2>
      <form class="space-y-6">
        <div class="grid grid-cols-3 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">姓*</label>
            <input type="text" class="w-full border rounded p-2" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">名*</label>
            <input type="text" class="w-full border rounded p-2" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">称谓*</label>
            <select class="w-full border rounded p-2">
              <option>请选择</option>
              <option>先生</option>
              <option>女士</option>
            </select>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">手机号码*</label>
          <input type="tel" class="w-full border rounded p-2" />
        </div>

        <div class="grid grid-cols-3 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">省份*</label>
            <select class="w-full border rounded p-2">
              <option>请选择所在省份</option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">城市*</label>
            <select class="w-full border rounded p-2">
              <option>请选择城市</option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">地区*</label>
            <select class="w-full border rounded p-2">
              <option>请选择地区</option>
            </select>
          </div>
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">详细地址*</label>
          <input type="text" class="w-full border rounded p-2" placeholder="请输入详细地址" />
        </div>

        <div class="flex items-center">
          <input type="checkbox" class="mr-2" />
          <span class="text-sm text-gray-600">设为默认地址</span>
        </div>

        <button type="submit" class="w-full bg-black text-white py-2 rounded">
          保存
        </button>
      </form>
    </div>
  </div>
</template>

<style scoped>

</style>
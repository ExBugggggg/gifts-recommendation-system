<template>
  <div class="w-3/4">
    <form class="space-y-4">
      <div class="flex space-x-4">
        <div class="flex-1">
          <label class="block mb-2">姓*</label>
          <input type="text" class="w-full p-2 border" />
        </div>
        <div class="flex-1">
          <label class="block mb-2">名*</label>
          <input type="text" class="w-full p-2 border" />
        </div>
        <div class="flex-1">
          <label class="block mb-2">称谓*</label>
          <select class="w-full p-2 border">
            <option>先生</option>
            <option>女士</option>
          </select>
        </div>
      </div>
      <div>
        <label class="block mb-2">手机号*</label>
        <input type="text" class="w-full p-2 border" />
      </div>
      <div class="flex space-x-4">
        <div class="flex-1">
          <label class="block mb-2">生日信息</label>
          <input type="text" class="w-full p-2 border" placeholder="年" />
        </div>
        <div class="flex-1">
          <label class="block mb-2">&nbsp;</label>
          <input type="text" class="w-full p-2 border" placeholder="月" />
        </div>
        <div class="flex-1">
          <label class="block mb-2">&nbsp;</label>
          <input type="text" class="w-full p-2 border" placeholder="日" />
        </div>
      </div>
      <div class="flex space-x-4">
        <div class="flex-1">
          <label class="block mb-2">纪念日</label>
          <input type="text" class="w-full p-2 border" placeholder="年" />
        </div>
        <div class="flex-1">
          <label class="block mb-2">&nbsp;</label>
          <input type="text" class="w-full p-2 border" placeholder="月" />
        </div>
        <div class="flex-1">
          <label class="block mb-2">&nbsp;</label>
          <input type="text" class="w-full p-2 border" placeholder="日" />
        </div>
      </div>
      <div class="flex space-x-4">
        <div class="flex-1">
          <label class="block mb-2">尺码</label>
          <input type="text" class="w-full p-2 border" placeholder="戒指尺码" />
        </div>
      </div>
      <button type="submit" class="w-full bg-black text-white py-2">
        保存
      </button>
    </form>
  </div>
</template>
<script setup></script>

<template>
    <div class="w-3/4">
        <div class="bg-white p-6 rounded-lg shadow">
        <h2 class="text-xl font-semibold mb-6">订单查询</h2>
        <form class="space-y-6">
            <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">手机号码*</label>
            <input type="tel" class="w-full border rounded p-2" placeholder="请输入手机号码" />
            </div>

            <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">图形验证码*</label>
            <div class="flex gap-2">
                <input type="text" class="flex-1 border rounded p-2" placeholder="请输入右图显示的验证码" />
                <button type="button" class="px-4 py-2 bg-black text-white rounded">77jd</button>
            </div>
            </div>

            <div>
             <label class="block text-sm font-medium text-gray-700 mb-1">手机验证码*</label>
            <div class="flex gap-2">
                <input type="text" class="flex-1 border rounded p-2" placeholder="请输入手机验证码" />
                <button type="button" class="px-4 py-2 bg-black text-white rounded">发送验证码</button>
            </div>
            </div>

            <div>
                <label class="block text-sm font-medium text-gray-700 mb-1">订单号</label>
                <input type="text" class="w-full border rounded p-2" placeholder="请输入订单号" />
            </div>

            <button type="submit" class="w-full bg-black text-white py-2 rounded">
            查询
            </button>
        </form>
        </div>
    </div>
</template>
<script setup>
</script>
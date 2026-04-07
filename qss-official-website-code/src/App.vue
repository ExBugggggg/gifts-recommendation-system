<script setup>
// 导入Vue Router的RouterView组件，用于渲染当前路由对应的组件
import { RouterView } from 'vue-router'
</script>

<template>
  <!-- 路由视图容器，用于显示当前路由对应的组件内容 -->
  <RouterView />
</template>

<style lang="less" scoped>
// 定义全局高度变量
@height: 70px;

// 后端页面容器样式
#backend {
  background-color: #123456; // 设置背景颜色
  height: @height;           // 使用预定义的高度变量
  width: @weight;           // 设置宽度（注意：@weight变量未定义，可能需要修复）
  padding: 20px;            // 设置内边距
}
</style>

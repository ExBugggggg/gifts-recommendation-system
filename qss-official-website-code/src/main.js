// 导入Vue的createApp函数，用于创建Vue应用实例
import { createApp } from 'vue'
// 导入全局样式文件
import './style.css'
// 导入根组件App
import App from './App.vue'
// 导入路由配置
import router from './router/index'
// 引入Pinia
import { createPinia } from 'pinia'

// 创建Vue应用实例，使用路由插件，并挂载到id为app的DOM元素上
createApp(App).use(createPinia()).use(router).mount('#app')

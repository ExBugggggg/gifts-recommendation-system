<!--登录页-->
<template>
  <div
    class="border-l-4 border-red-400 bg-red-50 p-4 absolute top-12 left-0 right-0 w-1/2 mx-auto rounded-md shadow-md"
    v-if="phoneError.status"
  >
    <div class="flex">
      <div class="shrink-0">
        <XCircleIcon class="size-5 text-red-400" aria-hidden="true" />
      </div>
      <div class="ml-3">
        <p class="text-sm text-red-700">
          {{ phoneError.message }}
        </p>
      </div>
    </div>
  </div>
  <div class="flex items-start justify-center bg-white">
    <!-- 左侧登录区域 -->
    <div
      class="w-1/2 bg-white p-10 flex flex-col justify-center my-24 border-r-black border-r-2"
    >
      <h2 class="text-2xl font-semibold mb-4">登录</h2>
      <p class="text-gray-500 mb-20">请登录您的账户</p>
      <form>
        <div class="mb-4">
          <label for="phone" class="block text-sm font-medium text-gray-700"
            >手机号码</label
          >
          <input
            type="text"
            id="phone"
            v-model="phone"
            class="mt-1 block w-full px-4 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-black"
            @click.stop="phoneError.status = false"
            placeholder="请输入手机号"
            required
          />
        </div>
        <div class="mb-20">
          <label for="code" class="block text-sm font-medium text-gray-700">
            短信验证码
          </label>
          <div class="flex items-center">
            <input
              type="text"
              id="code"
              class="mt-1 block w-9/12 px-4 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-black"
              placeholder="请输入验证码"
              required
              v-model="code"
            />
            <button
              type="button"
              class="w-3/12 ml-2 px-4 py-3 mt-1 bg-black text-white text-sm font-semibold rounded-md focus:outline-none focus:ring-2 focus:ring-black"
              :class="{ 'bg-gray-500': countdown !== 0 }"
              @click="sendCode"
              :disabled="countdown !== 0"
            >
              <span v-if="countdown !== 0">{{ countdown }}后重新发送</span>
              <span v-else>获取短信验证码</span>
            </button>
          </div>
        </div>
        <button
          type="submit"
          class="w-full py-2 bg-black text-white font-semibold rounded-md focus:outline-none focus:ring-2 focus:ring-black"
          @click.prevent="handleLogin"
        >
          登录
        </button>
      </form>
    </div>

    <!-- 右侧注册区域 -->
    <div class="w-1/2 bg-white p-10 flex flex-col justify-center mt-24">
      <h2 class="text-2xl font-semibold mb-4">创建新账户</h2>
      <p class="text-gray-500 mb-24">
        为了方便您快结算、查看心愿清单和购物车，请您创建自己的账户。
      </p>
      <button
        @click="$router.push({ name: 'register' })"
        class="w-full py-2 bg-black text-white font-semibold rounded-md focus:outline-none focus:ring-2 focus:ring-black"
      >
        注册
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from "vue";
import { XCircleIcon } from "@heroicons/vue/20/solid";
import { useRouter } from "vue-router";
import { useUserStore } from "@stores/userStore";

// 表单数据
const phone = ref("");
const code = ref("");
const loading = ref(false);
const countdown = ref(0);
const router = useRouter();
const userStore = useUserStore();
const phoneError = reactive({
  status: false,
  message: "",
});

// 登录处理
const handleLogin = async () => {
  try {
    loading.value = true;
    // 模拟登录成功
    if (phone.value === "18059730910" && code.value === "123456") {
      // 存储登录状态
      userStore.setUserInfo({
        id: 1,
        firstname: "恩",
        lastname: "肖",
        gender: "男",
        address: "福建省福州市",
        token: "fake-token",
      });
      // 跳转到首页或其他页面
      router.push({ name: "account", query: { queryTitle: "order" } });
    } else {
      throw new Error("登录失败，请检查手机号码和验证码");
    }
  } catch (err) {
    phoneError.status = true;
    phoneError.message = err.message || "登录失败，请重试";
  } finally {
    loading.value = false;
  }
};

// 发送验证码
const sendCode = async () => {
  if (countdown.value > 0) return;
  if (!phone.value || !/^1[3-9]\d{9}$/.test(phone.value)) {
    phoneError.status = true;
    phoneError.message = "请输入有效的手机号码";
    closeAlert();
    return;
  }
  try {
    loading.value = true;
    countdown.value = 60;
    const timer = setInterval(() => {
      countdown.value--;
      if (countdown.value <= 0) {
        clearInterval(timer);
      }
    }, 1000);
  } catch (err) {
    phoneError.message = err.message || "发送验证码失败，请重试";
    phoneError.status = true;
  } finally {
    loading.value = false;
  }
};
// 计时器自动关闭Alert
const closeAlert = () => {
  setTimeout(() => {
    phoneError.status = false;
  }, 2000);
};
</script>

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

.disabled\:bg-gray-400:disabled {
  background-color: #9ca3af;
}
</style>

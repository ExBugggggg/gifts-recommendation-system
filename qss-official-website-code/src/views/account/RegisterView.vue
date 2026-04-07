<!--注册页-->
<template>
  <div
    class="border-l-4 border-red-400 bg-red-50 p-6 absolute top-12 left-0 right-0 w-1/2 mx-auto rounded-md shadow-md"
    v-if="errorMessage.status"
  >
    <div class="flex">
      <div class="shrink-0">
        <XCircleIcon class="size-5 text-red-400" aria-hidden="true" />
      </div>
      <div class="ml-3">
        <p class="text-sm text-red-700">
          {{ errorMessage.message }}
        </p>
      </div>
    </div>
  </div>
  <!-- 注册页主体内容 -->
  <div class="flex items-center flex-col mt-8">
    <span class="text-2xl font-semibold">用户注册</span>
    <span class="text-gray-500 mt-4"
      >为了方便您加快结算，查看心愿清单和购物车，请您创建属于自己的账户。</span
    >
    <div class="flex flex-row w-full">
      <div
        class="w-1/2 bg-white pt-10 px-10 flex flex-col justify-center mt-16 border-r-black border-r-2"
      >
        <form>
          <div class="mb-4">
            <label for="phone" class="block text-sm font-medium text-gray-700"
              >手机号码*</label
            >
            <input
              type="text"
              id="phone"
              v-model="registerForm.phone"
              class="mt-1 block w-full px-4 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-black"
              @click.stop="phoneError.status = false"
              placeholder="请输入手机号"
              required
            />
          </div>
          <div class="mb-4">
            <label for="code" class="block text-sm font-medium text-gray-700">
              图形验证码*
            </label>
            <div class="flex items-center">
              <input
                type="text"
                id="code"
                class="mt-1 block w-10/12 px-4 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-black"
                placeholder="请输入验证码"
                required
                v-model="registerForm.validationCode"
              />
              <button
                type="button"
                class="w-2/12 ml-2 px-4 py-6 mt-1 bg-[url('../../../public/images/validation_code.jpg')] bg-contain bg-no-repeat"
                @click="regenerateImageCode"
              ></button>
            </div>
          </div>
          <div class="mb-4">
            <label for="code" class="block text-sm font-medium text-gray-700">
              短信验证码*
            </label>
            <div class="flex items-center">
              <input
                type="text"
                id="code"
                class="mt-1 block w-9/12 px-4 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-black"
                placeholder="请输入验证码"
                required
                v-model="registerForm.code"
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
          <div class="mb-20">
            <div class="flex space-x-4">
              <div class="flex-1">
                <label class="block mb-2">姓*</label>
                <input
                  type="text"
                  class="w-full p-2 border"
                  v-model="registerForm.lastname"
                />
              </div>
              <div class="flex-1">
                <label class="block mb-2">名*</label>
                <input
                  type="text"
                  class="w-full p-2 border"
                  v-model="registerForm.firstname"
                />
              </div>
              <div class="flex-1">
                <label class="block mb-2">称谓*</label>
                <select class="w-full p-2 border" v-model="registerForm.gender">
                  <option>先生</option>
                  <option>女士</option>
                </select>
              </div>
            </div>
          </div>
        </form>
      </div>
      <div class="w-1/2 bg-white p-10 flex flex-col justify-start mt-16">
        <p><span class="text-red-500">*</span>为必填项</p>
        <p class="text-gray-500 mt-2">
          我们致力于保护您的个人信息，请借此机会查阅我们的<span
            class="text-sky-500 cursor-pointer"
            >隐私政策</span
          >。<br />
          为了向您提供最优质的服务，如我们隐私政策所述，我们可能需要将您的个人信息传输给情深声的关联公司。
        </p>
        <div class="mt-2">
          <fieldset>
            <div class="space-y-1">
              <div class="flex gap-3">
                <div class="flex h-6 shrink-0 items-center">
                  <div class="group grid size-4 grid-cols-1">
                    <input
                      id="agreementFirst"
                      aria-describedby="agreement-first-description"
                      name="agreementFirst"
                      v-model="registerForm.agreementCheckedFirst"
                      type="checkbox"
                      class="col-start-1 row-start-1 appearance-none rounded-sm border border-gray-300 bg-white checked:border-gray-950 checked:bg-gray-950 indeterminate:border-gray-950 indeterminate:bg-gray-950 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gray-950 disabled:border-gray-300 disabled:bg-gray-100 disabled:checked:bg-gray-100 forced-colors:appearance-auto"
                    />
                    <svg
                      class="pointer-events-none col-start-1 row-start-1 size-3.5 self-center justify-self-center stroke-white group-has-[:disabled]:stroke-gray-950/25"
                      viewBox="0 0 14 14"
                      fill="none"
                    >
                      <path
                        class="opacity-0 group-has-[:checked]:opacity-100"
                        d="M3 8L6 11L11 3.5"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                      />
                      <path
                        class="opacity-0 group-has-[:indeterminate]:opacity-100"
                        d="M3 7H11"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                      />
                    </svg>
                  </div>
                </div>
                <div class="text-sm/6">
                  <p id="agreement-first-description" class="text-gray-500">
                    我同意按照<span class="text-sky-500 cursor-pointer"
                      >隐私政策</span
                    >告知的内容将我的个人信息传输至情深声相关公司。
                  </p>
                </div>
              </div>
              <div class="flex gap-3">
                <div class="flex h-6 shrink-0 items-center">
                  <div class="group grid size-4 grid-cols-1">
                    <input
                      id="agreementSecond"
                      aria-describedby="agreement-second-description"
                      name="agreementSecond"
                      type="checkbox"
                      v-model="registerForm.agreementCheckedSecond"
                      class="col-start-1 row-start-1 appearance-none rounded-sm border border-gray-300 bg-white checked:border-gray-950 checked:bg-gray-950 indeterminate:border-gray-950 indeterminate:bg-gray-950 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gray-950 disabled:border-gray-300 disabled:bg-gray-100 disabled:checked:bg-gray-100 forced-colors:appearance-auto"
                    />
                    <svg
                      class="pointer-events-none col-start-1 row-start-1 size-3.5 self-center justify-self-center stroke-white group-has-[:disabled]:stroke-gray-950/25"
                      viewBox="0 0 14 14"
                      fill="none"
                    >
                      <path
                        class="opacity-0 group-has-[:checked]:opacity-100"
                        d="M3 8L6 11L11 3.5"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                      />
                      <path
                        class="opacity-0 group-has-[:indeterminate]:opacity-100"
                        d="M3 7H11"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                      />
                    </svg>
                  </div>
                </div>
                <div class="text-sm/6">
                  <p id="agreement-second-description" class="text-gray-500">
                    我同意通过本人提交的联系方式，接受与情深声的品牌作品、活动与服务相关的情深声通讯以获得相关信息。
                  </p>
                </div>
              </div>
              <div class="flex gap-3">
                <div class="flex h-6 shrink-0 items-center">
                  <div class="group grid size-4 grid-cols-1">
                    <input
                      id="agreementThird"
                      aria-describedby="agreement-third-description"
                      name="agreementThird"
                      type="checkbox"
                      v-model="registerForm.agreementCheckedThird"
                      class="col-start-1 row-start-1 appearance-none rounded-sm border border-gray-300 bg-white checked:border-gray-950 checked:bg-gray-950 indeterminate:border-gray-950 indeterminate:bg-gray-950 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gray-950 disabled:border-gray-300 disabled:bg-gray-100 disabled:checked:bg-gray-100 forced-colors:appearance-auto"
                    />
                    <svg
                      class="pointer-events-none col-start-1 row-start-1 size-3.5 self-center justify-self-center stroke-white group-has-[:disabled]:stroke-gray-950/25"
                      viewBox="0 0 14 14"
                      fill="none"
                    >
                      <path
                        class="opacity-0 group-has-[:checked]:opacity-100"
                        d="M3 8L6 11L11 3.5"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                      />
                      <path
                        class="opacity-0 group-has-[:indeterminate]:opacity-100"
                        d="M3 7H11"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                      />
                    </svg>
                  </div>
                </div>
                <div class="text-sm/6">
                  <p id="agreement-third-description" class="text-gray-500">
                    我以仔细阅读、理解并同意<span
                      class="text-sky-500 cursor-pointer"
                      >隐私政策</span
                    >、<span class="text-sky-500 cursor-pointer">销售条款</span
                    >及<span class="text-sky-500 cursor-pointer">退货政策</span
                    >。
                  </p>
                </div>
              </div>
            </div>
          </fieldset>
        </div>
      </div>
    </div>
    <div class="flex flex-row w-full justify-center mt-8 mb-16">
      <button
        type="submit"
        class="w-4/12 py-2 bg-black text-white font-semibold rounded-md focus:outline-none focus:ring-2 focus:ring-black"
        @click.prevent="handleRegister"
      >
        账户注册
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from "vue";
import { useRouter } from "vue-router";
import { XCircleIcon } from "@heroicons/vue/20/solid";

const router = useRouter();
// 表单数据
const registerForm = reactive({
  phone: "",
  code: "",
  validationCode: "",
  firstname: "",
  lastname: "",
  agreementCheckedFirst: true,
  agreementCheckedSecond: false,
  agreementCheckedThird: false,
  gender: "先生",
});

const errorMessage = reactive({
  message: "",
  status: false,
});

const loading = ref(false);
const countdown = ref(0);

const handleRegister = async () => {
  if (validateForm()) {
    router.push({ name: "login" });
  } else {
    return;
  }
  // 模拟注册成功
};
const regenerateImageCode = () => {
  // 重新生成图片码
};
// 表单验证
const validateForm = () => {
  if (!registerForm.phone || !/^1[3-9]\d{9}$/.test(registerForm.phone)) {
    errorMessage.message = "请输入有效的手机号码";
    errorMessage.status = true;
    closeAlert();
    return false;
  } else if (!registerForm.code || !/^\d{6}$/.test(registerForm.code)) {
    errorMessage.message = "请输入有效的短信验证码";
    errorMessage.status = true;
    closeAlert();
    return false;
  } else if (
    !registerForm.validationCode ||
    !/^\d{4}$/.test(registerForm.validationCode)
  ) {
    errorMessage.message = "请输入有效的图形验证码";
    errorMessage.status = true;
    closeAlert();
    return false;
  } else if (!registerForm.firstname) {
    errorMessage.message = "请输入名";
    errorMessage.status = true;
    closeAlert();
    return false;
  } else if (!registerForm.lastname) {
    errorMessage.message = "请输入姓";
    errorMessage.status = true;
    closeAlert();
    return false;
  } else if (
    !(
      registerForm.agreementCheckedFirst &&
      registerForm.agreementCheckedSecond &&
      registerForm.agreementCheckedThird
    )
  ) {
    errorMessage.message = "请阅读并同意用户协议和隐私政策";
    errorMessage.status = true;
    closeAlert();
    return false;
  }
  return true;
};

// 注册处理
// const handleRegister = async () => {
//   if (!validateForm()) return;

//   try {
//     loading.value = true;
//     error.value = "";
//     await register(form);
//     router.push("/login");
//   } catch (err) {
//     error.value = err.message || "注册失败，请重试";
//   } finally {
//     loading.value = false;
//   }
// };

const sendCode = async () => {
  if (countdown.value > 0) return;
  if (!registerForm.phone || !/^1[3-9]\d{9}$/.test(registerForm.phone)) {
    errorMessage.status = true;
    errorMessage.message = "请输入有效的手机号码";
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
    errorMessage.message = err.message || "发送验证码失败，请重试";
    errorMessage.status = true;
  } finally {
    loading.value = false;
  }
};

// 计时器自动关闭Alert
const closeAlert = () => {
  setTimeout(() => {
    errorMessage.status = false;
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

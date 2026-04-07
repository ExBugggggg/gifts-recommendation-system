<template>
  <div
    class="min-h-screen flex flex-col bg-gradient-to-b from-rose-50 via-rose-50/70 to-white"
  >
    <header class="container mx-auto px-4 pt-8">
      <button
        class="inline-flex items-center gap-2 text-rose-500 hover:text-rose-600"
        @click="$router.push({ name: 'chatIntroduce' })"
      >
        <span class="text-xl">←</span><span class="text-sm">返回</span>
      </button>
      <h1
        class="mt-4 mb-1 text-center text-4xl md:text-5xl font-serif tracking-wide text-rose-900"
      >
        Loving Voice
      </h1>
    </header>

    <main
      class="flex flex-col flex-grow items-center justify-start px-4 bg-red-50 pb-12"
    >
      <!-- 对话列表 -->
      <section class="w-full max-w-2xl mt-10">
        <div
          ref="chatBoxRef"
          class="h-[44vh] md:h-[55vh] rounded-2xl bg-white/90 border border-rose-100 shadow-inner p-4 overflow-y-auto"
        >
          <div
            v-if="messages.length === 0"
            class="text-center text-sm text-rose-400 py-8"
          >
            开始对话吧～你可以直接输入想法，或点击上面的示例问题。
          </div>

          <div
            v-for="(m, idx) in messages"
            :key="idx"
            class="mb-3 flex"
            :class="m.role === 'user' ? 'justify-end' : 'justify-start'"
          >
            <!-- 机器人头像 -->
            <div v-if="m.role === 'assistant'" class="mr-2 shrink-0 mt-1">
              <div
                class="size-7 rounded-full bg-rose-200 grid place-items-center text-rose-700 text-xs"
              >
                AI
              </div>
            </div>

            <!-- 气泡 -->
            <div
              class="max-w-[78%] rounded-2xl px-3.5 py-2 text-sm leading-6"
              :class="
                m.role === 'user'
                  ? 'bg-rose-500 text-white rounded-br-sm'
                  : 'bg-rose-50 text-rose-900 border border-rose-100 rounded-bl-sm'
              "
            >
              <div v-if="m.role === 'assistant'">
                <p
                  v-if="m.done && m.content"
                  class="break-words"
                  v-html="m.content"
                  :key="m.version"
                ></p>

                <!-- 助手：完成但无内容（兜底） -->
                <p v-else-if="m.done && !m.content" class="break-words">
                  抱歉，AI暂时无法回答您的问题，请稍后再试～
                </p>

                <!-- 助手：流式阶段显示 typing dots（你要求保留的动画） -->
                <p v-else class="inline-flex items-center gap-1">
                  <span class="typing-dot"></span>
                  <span class="typing-dot"></span>
                  <span class="typing-dot"></span>
                </p>
              </div>
              <div v-else>
                <p class="break-words">{{ m.content }}</p>
              </div>
              <div
                class="mt-1.5 text-[11px] opacity-70"
                :class="m.role === 'user' ? 'text-white' : 'text-rose-500'"
              >
                {{ formatTime(m.time) }}
              </div>
            </div>

            <!-- 用户头像 -->
            <div v-if="m.role === 'user'" class="ml-2 shrink-0 mt-1">
              <div
                class="size-7 rounded-full bg-rose-500 grid place-items-center text-white text-xs"
              >
                我
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 输入区 -->
      <div class="w-full max-w-2xl mt-4">
        <textarea
          placeholder="说出你的心愿，我来为你推荐"
          class="w-full resize-none rounded-2xl border border-rose-100 bg-white shadow px-4 py-3 focus:outline-none focus:ring-2 focus:ring-rose-300 min-h-[120px] text-gray-700"
          v-model="message"
          ref="inputRef"
        />
        <div class="text-right mt-2">
          <button
            class="bg-rose-500 text-white px-6 py-2 rounded-full hover:bg-rose-600 transition-colors"
            @click="sendMessage"
          >
            发送
          </button>
          <button
            class="bg-rose-300 text-white px-6 py-2 ml-4 rounded-full hover:bg-rose-600 transition-colors"
            @click="closeConversation"
          >
            结束对话
          </button>
        </div>
      </div>

      <!-- 原有弹窗 -->
      <div
        v-if="isPopupVisible"
        class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50"
      >
        <div class="bg-white rounded-lg p-8 max-w-md w-full mx-4">
          <div class="text-center">
            <h3 class="text-xl font-semibold mb-4">{{ tip.title }}</h3>
            <p class="text-gray-600 mb-6" v-html="tip.content"></p>
            <button
              @click="closePopup"
              class="bg-black text-white px-6 py-2 rounded-lg hover:bg-gray-800 transition-colors"
            >
              确定
            </button>
            <button
              @click="cancelPopup"
              class="bg-black text-white px-6 py-2 ml-5 rounded-lg hover:bg-gray-800 transition-colors"
            >
              取消
            </button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import {
  startConversation,
  selectRecommendationItems,
  endConversation,
} from "@/apis/chat";

const route = useRoute();
const router = useRouter();
/* 旧有逻辑 */
const isPopupVisible = ref(false);
const selectedItems = ref([]); // 记录用户点击的推荐
const tip = reactive({
  title: "温馨提示",
  content: "该功能尚未开放！敬请期待。",
});
const message = ref("");
const closePopup = () => {
  isPopupVisible.value = false;
  if (confirmStatus.value === 1) {
    // 创建新的对话
    confirmStatus.value = 0;
    startConversation().then((res) => {
      router.push({ name: "chat", query: { uuid: res.data.uuid } });
    });
  } else if (confirmStatus.value === 2) {
    // 结束当前对话
    confirmStatus.value = 0;
    endConversation({ uuid: route.query.uuid }).catch((e) => {
      console.error("Failed to end conversation:", e);
    });
    router.push({ name: "chatIntroduce" });
  }
};
const cancelPopup = () => {
  isPopupVisible.value = false;
  if (confirmStatus.value === 2) {
    // 取消结束对话
    confirmStatus.value = 0;
  }
};
const openPopup = () => {
  isPopupVisible.value = true;
};
const confirmStatus = ref(0); // 1: 创建新的对话
const isException = ref(false);
/* 新增：对话数据 */
const messages = ref([
  // 可预置欢迎消息
  {
    role: "assistant",
    content:
      "你好～我是送礼AI小助手，告诉我你的需求，我会尽量帮助你快速找到合适的礼物。另外，如果可以的话，帮忙填填这份<a href='https://www.wjx.cn/vm/exItSfF.aspx' target='_blank' class='font-black'>《反馈问卷》</a>～",
    time: Date.now(),
    done: true,
  },
]);
const chatBoxRef = ref(null);
const inputRef = ref(null);
/* 页面加载后，自动聚焦输入框 */
onMounted(async () => {
  document.addEventListener("click", onDocClick);
  if (route.query.uuid) {
    // 有uuid，尝试恢复对话
    try {
      const res = await startConversation({ uuid: route.query.uuid });
      if (res && res.data) {
        // 恢复历史消息，添加历史消息
        messages.value = messages.value.concat(
          res.data.data.map((msg) => ({
            role: msg.role,
            content: msg.content,
            time: msg.timestamp || Date.now(),
            done: true,
          }))
        );
      }
    } catch (error) {
      console.error("恢复对话失败:", error);
      tip.content =
        "无法恢复历史对话，可能是会话已过期或不存在。<br><b>是否创建新的对话？</b>";
      confirmStatus.value = 1;
      openPopup();
    }
  } else {
    // 没有uuid，尝试从query参数恢复
    message.value = route.query.q || "";
  }
  inputRef.value?.focus();
  nextTickScrollBottom();
});
onUnmounted(() => {
  document.removeEventListener("click", onDocClick);
});
/* 发送并进入对话 */
const sendMessage = async () => {
  if (message.value.trim() === "") {
    tip.content = "请输入内容，发送消息不能为空。";
    openPopup();
    return;
  }

  if (validateInput(message.value)) {
    tip.content = validateInput(message.value);
    openPopup();
    return;
  }

  // 1. 插入用户消息
  const userText = message.value.trim();
  messages.value.push({ role: "user", content: userText, time: Date.now() });
  message.value = "";
  nextTickScrollBottom();

  // 2. 插入一个空的 AI 消息，用来逐步填充
  const aiMsg = {
    role: "assistant",
    content: "",
    time: Date.now(),
    raw: "",
    done: false,
    version: 0,
  };
  const aiIndex = messages.value.push(aiMsg) - 1;
  nextTickScrollBottom();

  // 3. 调用后端 SSE 接口，只需要发送用户输入的内容，不需要上下文
  const resp = await fetch(
    `${import.meta.env.VITE_APP_API_URL}/chat/process_conversation`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "text/event-stream",
      },
      body: JSON.stringify({ message: userText, uuid: route.query.uuid }),
    }
  );
  if (!resp.ok) {
    isException.value = true;
    messages.value[aiIndex].content = "";
    nextTickScrollBottom();
    return;
  }
  const reader = resp.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buffer = "";
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });

    // 以 SSE 事件为单位切割（\n\n）
    let idx;
    while ((idx = buffer.indexOf("\n\n")) !== -1) {
      const rawEvent = buffer.slice(0, idx);
      buffer = buffer.slice(idx + 2);

      // 一次事件内可能有多行 data:
      const lines = rawEvent.split("\n");
      for (const line of lines) {
        if (!line.startsWith("data:")) continue;

        const data = line.slice(5).trim();
        if (!data) continue;

        if (data === "[DONE]") {
          // —— 流结束：统一清洗 + 一次性渲染 —— //
          const html = sanitizeHtml(messages.value[aiIndex].raw || "");
          messages.value[aiIndex].content = html;
          messages.value[aiIndex].done = true;
          messages.value[aiIndex].version =
            (messages.value[aiIndex].version || 0) + 1;
          nextTickScrollBottom();
          return; // 结束整个读取流程
        }

        // —— 流式阶段：只累计到 raw，不做 v-html 注入 —— //
        messages.value[aiIndex].raw =
          (messages.value[aiIndex].raw || "") + data;
      }
    }
  }
  if (!messages.value[aiIndex].done) {
    const html = sanitizeHtml(messages.value[aiIndex].raw || "");
    messages.value[aiIndex].content = html;
    messages.value[aiIndex].done = true;
    messages.value[aiIndex].version =
      (messages.value[aiIndex].version || 0) + 1;
    nextTickScrollBottom();
  }
};

/* 辅助：滚动到底 */
function nextTickScrollBottom() {
  requestAnimationFrame(() => {
    chatBoxRef.value?.scrollTo({
      top: chatBoxRef.value.scrollHeight,
      behavior: "smooth",
    });
  });
}

/* 时间格式 */
function formatTime(ts) {
  const d = new Date(ts);
  const hh = String(d.getHours()).padStart(2, "0");
  const mm = String(d.getMinutes()).padStart(2, "0");
  return `${hh}:${mm}`;
}

/* 结束对话 */
function closeConversation() {
  tip.content = "是否结束当前对话？结束后将无法恢复。<br><b>是否确认？</b>";
  confirmStatus.value = 2; // 结束当前对话
  openPopup();
}

function sanitizeHtml(html) {
  return html
    .replace(/<buttontype=/gi, "<button type=") // 修正 buttontype
    .replace(/"(\s*)"data-/g, '" data-') // 修正属性之间缺空格
    .replace(/<\/buttontype/gi, "</button"); // 修正错误结束标签
}

/* 定义一个校验函数 */
function validateInput(input) {
  const text = input.trim();

  // 1. 判空
  if (!text) {
    return "请输入内容，消息不能为空。";
  }

  // 2. 长度限制（例：超过 500 字不允许）
  if (text.length > 500) {
    return "输入内容过长，请不要超过 500 字。";
  }

  // 3. 特殊字符过滤（例：禁止纯表情、SQL 注入关键字等）
  const forbiddenPattern =
    /<script|<\/script>|select|insert|delete|update|drop/gi;
  if (forbiddenPattern.test(text)) {
    return "输入内容包含非法字符。";
  }

  // 4. 其他自定义规则（例：只允许中英文、数字和常见标点）
  const allowedPattern = /^[\u4e00-\u9fa5_a-zA-Z0-9\s.，!?，。,？！～、-]+$/;
  if (!allowedPattern.test(text)) {
    return "输入内容包含不支持的字符。";
  }

  // 验证通过
  return null;
}

function onDocClick(e) {
  const raw = e.target;
  const el = raw && raw.nodeType === Node.TEXT_NODE ? raw.parentElement : raw;
  const btn = el && el.closest ? el.closest(".gift-like") : null;
  if (!btn) return;

  try {
    const json = btn.getAttribute("data-payload") || "{}";
    const payload = JSON.parse(json);

    if (!selectedItems.value.includes(payload.index)) {
      selectedItems.value.push(payload.index);
    }
    selectRecommendationItems({
      uuid: route.query.uuid,
      selected_recommended_items: selectedItems.value,
    }).catch((e) => {
      console.error("Failed to select recommendation items:", e);
    });
  } catch (e) {
    console.error("Failed to parse payload:", e);
  }
}
</script>

<style scoped>
/* 轻微过渡 */
.fade-slide-enter-from,
.fade-slide-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}
.fade-slide-enter-to,
.fade-slide-leave-from {
  opacity: 1;
  transform: translateY(0);
}
.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all 0.2s ease;
}

/* typing dots */
.typing-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: rgba(244, 63, 94, 0.65); /* rose-500 */
  display: inline-block;
  animation: blink 1.2s infinite ease-in-out;
}
.typing-dot:nth-child(2) {
  animation-delay: 0.15s;
}
.typing-dot:nth-child(3) {
  animation-delay: 0.3s;
}
@keyframes blink {
  0%,
  80%,
  100% {
    opacity: 0.2;
    transform: translateY(0);
  }
  40% {
    opacity: 1;
    transform: translateY(-2px);
  }
}
</style>

<template>
  <div
    class="min-h-screen bg-gradient-to-b from-rose-50 via-rose-50/70 to-white"
  >
    <!-- 顶部 -->
    <header class="container mx-auto px-4 pt-8">
      <button
        class="inline-flex items-center gap-2 text-rose-500 hover:text-rose-600"
        @click="$router.push({ name: 'home' })"
      >
        <span class="text-xl">←</span><span class="text-sm">返回</span>
      </button>
      <h1
        class="mt-4 text-center text-4xl md:text-5xl font-serif tracking-wide text-rose-900"
      >
        Loving Voice
      </h1>
      <p class="mt-3 text-center text-rose-600/80">
        送礼不止是“买东西”，更是把<strong class="text-rose-600/90">心意</strong
        >讲给对方听。
      </p>
    </header>

    <div class="container mx-auto px-4 space-y-10 md:space-y-14 pt-8">
      <!-- 英雄故事 -->
      <section class="container mx-auto px-4">
        <div
          class="relative overflow-hidden rounded-3xl border border-rose-100 bg-white/80 backdrop-blur-sm shadow-[0_20px_60px_-24px_rgba(244,114,182,0.25)]"
        >
          <div
            class="pointer-events-none absolute -top-24 -right-20 h-64 w-64 rounded-full bg-rose-200/30 blur-2xl"
          ></div>
          <div
            class="pointer-events-none absolute -bottom-28 -left-16 h-72 w-72 rounded-full bg-rose-100/50 blur-2xl"
          ></div>

          <div class="p-6 md:p-10 grid md:grid-cols-5 gap-6">
            <div class="md:col-span-3">
              <h2 class="text-2xl md:text-3xl font-semibold text-rose-900">
                一份礼物，讲一个故事
              </h2>
              <p class="mt-3 leading-8 text-rose-800/90">
                去年七夕，他送了她一束常青藤——
                <span class="font-medium">“愿关系像它一样，一直生长”</span>。
                她笑着说：<em>“你记得我在阳台养的那盆。”</em>
                他只是把细节交给了我们：场景、预算、她喜欢的小事。
                我们把<strong>记忆</strong>和<strong>心意</strong>编成礼物。
              </p>

              <!-- 快捷场景 -->
              <div class="mt-5 flex flex-wrap gap-3">
                <button
                  v-for="(s, i) in sceneChips"
                  :key="i"
                  class="rounded-full border border-rose-200 bg-rose-50 px-3.5 py-1.5 text-sm text-rose-700 hover:bg-white transition"
                  @click="useScene(s)"
                >
                  {{ s }}
                </button>
              </div>
            </div>

            <!-- 右侧引导卡 -->
            <div class="md:col-span-2">
              <div
                class="rounded-2xl border border-rose-100 bg-rose-50/60 p-5 md:p-6 h-full flex flex-col"
              >
                <div class="text-rose-700">
                  <p class="text-sm uppercase tracking-widest opacity-60">
                    今日灵感
                  </p>
                  <blockquote class="mt-2 text-lg leading-8">
                    “最好的礼物，总能把<strong>对方的日常</strong>变得不一样。”
                  </blockquote>
                </div>
                <ul class="mt-5 space-y-3 text-rose-700/90 text-sm leading-6">
                  <li class="flex gap-2">
                    <span>•</span> 告诉我：对象/关系、场景、预算、喜好
                  </li>
                  <li class="flex gap-2">
                    <span>•</span> 我会先给<strong>方向</strong>，再给<strong
                      >具体清单</strong
                    >
                  </li>
                  <li class="flex gap-2">
                    <span>•</span> 支持分档推荐与个性备注（过敏/禁忌）
                  </li>
                </ul>
                <button
                  class="mt-6 inline-flex items-center justify-center gap-2 rounded-full px-5 py-3 bg-rose-500 text-white font-medium shadow-lg hover:bg-rose-600 active:scale-95 transition"
                  @click="startChat"
                >
                  开始聊天
                  <svg
                    class="w-5 h-5"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="1.8"
                      d="M13.5 4.5 21 12l-7.5 7.5M21 12H3"
                    />
                  </svg>
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 三张卡 -->
      <section class="container mx-auto px-4">
        <div class="grid md:grid-cols-3 gap-5">
          <div
            class="rounded-2xl border border-rose-100 bg-white p-6 shadow-sm"
          >
            <p class="text-sm text-rose-500/80">为什么送礼难？</p>
            <h3 class="mt-1 text-lg font-semibold text-rose-900">
              信息太多，时间太少
            </h3>
            <p class="mt-2 text-rose-700/90 leading-7">
              我们从<strong>场景与人</strong>出发，筛掉不相关的选择，给出清晰方向。
            </p>
          </div>
          <div
            class="rounded-2xl border border-rose-100 bg-white p-6 shadow-sm"
          >
            <p class="text-sm text-rose-500/80">我该怎么开口？</p>
            <h3 class="mt-1 text-lg font-semibold text-rose-900">
              只需四个要素
            </h3>
            <p class="mt-2 text-rose-700/90 leading-7">
              对象关系 · 场景 · 预算 · 喜好/禁忌。
            </p>
            <div class="mt-3 flex flex-wrap gap-2">
              <span
                class="rounded-full bg-rose-50 px-3 py-1 text-xs text-rose-700 border border-rose-100"
                >纪念日</span
              >
              <span
                class="rounded-full bg-rose-50 px-3 py-1 text-xs text-rose-700 border border-rose-100"
                >500～800 元</span
              >
              <span
                class="rounded-full bg-rose-50 px-3 py-1 text-xs text-rose-700 border border-rose-100"
                >简约优雅</span
              >
            </div>
          </div>
          <div
            class="rounded-2xl border border-rose-100 bg-white p-6 shadow-sm"
          >
            <p class="text-sm text-rose-500/80">我们怎么做？</p>
            <h3 class="mt-1 text-lg font-semibold text-rose-900">
              把细节变成方案
            </h3>
            <p class="mt-2 text-rose-700/90 leading-7">
              先给 3 个方向，再给品牌与商品清单，附“为何适合她”的理由。
            </p>
          </div>
        </div>
      </section>
    </div>

    <!-- 底部 CTA -->
    <footer
      class="sticky bottom-0 bg-gradient-to-t from-white to-transparent py-5"
    >
      <div class="container mx-auto px-4 flex justify-center">
        <button
          class="inline-flex items-center gap-2 rounded-full px-6 py-3 bg-rose-500 text-white font-medium shadow-lg hover:bg-rose-600 active:scale-95 transition"
          @click="startChat"
        >
          现在就开始为 TA 选礼物
          <svg
            class="w-5 h-5"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="1.8"
              d="M13.5 4.5 21 12l-7.5 7.5M21 12H3"
            />
          </svg>
        </button>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { startConversation } from "@/apis/chat";

const router = useRouter();

// 展示在故事区下的场景 chips
const sceneChips = ref([
  "七夕 · 想更走心",
  "生日 · 预算 500～800",
  "第一次见家长",
  "结婚纪念日",
  "圣诞交换礼物",
]);

async function useScene(s) {
  const hint = `【${s}】请给我 3 个方向 + 具体清单，并说明为何适合。对象：女友；风格：简约优雅；预算：500～800 元。`;
  router.push({
    name: "chat",
    query: {
      uuid: await startConversation().then((res) => res.data.uuid),
      q: hint,
    },
  });
}

async function startChat() {
  try {
    router.push({
      name: "chat",
      query: { uuid: await startConversation().then((res) => res.data.uuid) },
    });
  } catch (err) {
    alert(err.message || "请求失败，请稍后再试");
  }
}
</script>

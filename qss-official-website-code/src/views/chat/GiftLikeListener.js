import { onMounted, onBeforeUnmount } from "vue";

export function useGiftLikeListener(onLike) {
  const handler = (e) => {
    const target = e.target.closest(".gift-like");
    if (!target) return;

    try {
      const raw = target.getAttribute("data-payload") || "{}";
      const payload = JSON.parse(raw); // { index, name, price }
      if (onLike) {
        onLike(payload);
      }
    } catch (err) {
      console.error("解析点赞按钮数据失败:", err);
    }
  };

  onMounted(() => {
    document.addEventListener("click", handler);
  });

  onBeforeUnmount(() => {
    document.removeEventListener("click", handler);
  });
}

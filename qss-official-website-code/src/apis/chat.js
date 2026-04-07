import { get, post } from "@/apis";
// 开始对话接口
const startConversation = (params) => {
  return get("/chat/start_conversation", params);
};
const selectRecommendationItems = (params) => {
  return post("/chat/select_recommended_items", params);
};
const endConversation = (params) => {
  return get("/chat/end_conversation", params);
};

export { startConversation, selectRecommendationItems, endConversation };

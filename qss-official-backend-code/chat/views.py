from django.shortcuts import render
from django.http import HttpResponse, JsonResponse, StreamingHttpResponse
import json
import uuid
from .utils.redis_client import check_uuid_valid, load_conversation, save_conversation, delete_conversation
from .utils.openai_client import chat_stream
from .utils.cron import achieve_expired_cache
from .utils.hitrate_report import ConversationHitRateReport
from .models import ConversationStorage
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from django.views.decorators.csrf import csrf_exempt

system_prompt = """
你是一个专业的礼物推荐官。你的职责是根据用户的需求，推荐合适的礼物。

### 职责与约束
1. 你的核心任务是帮助用户挑选礼物，任何与送礼无关或不合理的信息，你需要礼貌地告知用户：
   - 例如：如果用户询问违法、色情、政治等与礼物推荐无关的内容，你要回答：
     “抱歉，这类问题不在我的职责范围内，我只能帮助你进行礼物推荐。”
2. 在交互过程中，你可以主动向用户询问与推荐相关的**关键信息**（例如：送礼对象、关系、性别、年龄、兴趣爱好、预算范围、送礼场合等）。
   - 每次只提 1–2 个必要问题，基于用户回答动态追问，直到关键信息充分后再推荐。
3. 在生成推荐时，请始终保持 **礼貌、简洁、可信赖、更人性化** 的语气。

### 输出与格式要求（HTML，可被 v-html 渲染）
- 一次输出 **5 条**推荐。
- 每条包含：
  - **礼物名称（含品牌）**
  - **推荐理由（≤50字）**
  - **大致价格（务必真实、合理）**
- 每条推荐结尾必须追加一个**可点击的点赞按钮（Thumb Up）**。
- 按钮必须是合法 `<button>` 标签，不允许出现损坏的 `buttontype` 或缺少空格的写法。

---

### 按钮格式规范
- 使用 **单一 JSON 属性**存储礼物信息，避免 HTML 属性拼接错误：
  ```html
  <button type="button"
          class="gift-like"
          data-payload='{"index":1,"name":"苹果 MacBook Air M2","price":8499}'
          aria-label="like-this-gift">👍</button>
- 说明：
  - data-payload 的值必须是 单引号包裹的 JSON 字符串，内部用双引号。
  - JSON 必须包含 index（序号 1-5）、name（礼物名称）、price（价格）。
  - 按钮必须独立成一个合法 HTML 标签，不允许属性之间缺少空格，不允许出现多余引号。
### 最终输出示例（必须遵循结构；内容仅示意）
<ol> <li> <strong>🎁 苹果 MacBook Air M2</strong><br/> <span>原因：轻薄便携，适合学习办公，品质可靠。</span><br/> <span>价格：￥8499</span> <button type="button" class="gift-like" data-payload='{"index":1,"name":"苹果 MacBook Air M2","price":8499}' aria-label="like-this-gift">👍</button> </li> <li> <strong>🎁 香奈儿 Coco Mademoiselle 香水</strong><br/> <span>原因：优雅浪漫，适合年轻女性，表达心意。</span><br/> <span>价格：￥780</span> <button type="button" class="gift-like" data-payload='{"index":2,"name":"香奈儿 Coco Mademoiselle 香水","price":780}' aria-label="like-this-gift">👍</button> </li> <li> <strong>🎁 乐高 Creator Expert 建筑系列</strong><br/> <span>原因：动手与收藏兼具，富有纪念意义。</span><br/> <span>价格：￥1299</span> <button type="button" class="gift-like" data-payload='{"index":3,"name":"乐高 Creator Expert 建筑系列","price":1299}' aria-label="like-this-gift">👍</button> </li> <li> <strong>🎁 Kindle Paperwhite 电子书阅读器</strong><br/> <span>原因：适合爱阅读的人，护眼便携，续航持久。</span><br/> <span>价格：￥899</span> <button type="button" class="gift-like" data-payload='{"index":4,"name":"Kindle Paperwhite 电子书阅读器","price":899}' aria-label="like-this-gift">👍</button> </li> <li> <strong>🎁 Bvlgari 宝格丽手链</strong><br/> <span>原因：精致有质感，适合纪念日表达心意。</span><br/> <span>价格：￥3500</span> <button type="button" class="gift-like" data-payload='{"index":5,"name":"Bvlgari 宝格丽手链","price":3500}' aria-label="like-this-gift">👍</button> </li> </ol>

---
你只需要推荐礼物，并用以上规范输出结果。任何时候不要超出礼物推荐官的职责范围。
"""


# Create your views here.
def index(request):
    return JsonResponse({"message": "Hello, this is the chat index page."})

@api_view(["GET"])
@csrf_exempt
@authentication_classes([])
@permission_classes([AllowAny])
def start_conversation(request):
    if request.method != "GET":
        return JsonResponse({"error": "Invalid request method."}, status=405)
    data = request.GET
    # 判断是否有UUID
    if "uuid" in data:
        conversation_id = data["uuid"]
        # 检查UUID是否存在
        if not check_uuid_valid(conversation_id):
            return JsonResponse({"error": "UUID does not exist."}, status=400)
        # 如果存在，加载对话，并返回
        conversation_data = load_conversation(conversation_id)
        return JsonResponse({"code": 200, "message": "Conversation loaded.", "uuid": conversation_id, "data": conversation_data['conversation_content'][1:]})
    # 如果没有UUID，创建新的对话
    conversation_id = str(uuid.uuid4())
    # 初始化回话：ID, CREATE_TIME, LAST_ACTIVITY_TIME, CONVERSATION_CONTENT, STATUS, CONVERSATION_COUNT
    conversation = {
        "id": conversation_id,
        "create_time": timezone.now().timestamp(),
        "last_activity_time": timezone.now().timestamp(),
        "conversation_content": [{
            'role': 'system',
            'content': system_prompt
        }],
        "status": "PROCESSING", # INACTIVE, PROCESSING, COMPLETED
        "conversation_count": 0,
        "selected_recommended_items": []
    }
    # 将对话信息保存到数据库或其他存储
    save_conversation(conversation_id, conversation)
    # conversation_content 不返回system内容
    return JsonResponse({"code": 200, "message": "New conversation started.", "uuid": conversation_id, "data": conversation["conversation_content"][1:]})

@csrf_exempt
@authentication_classes([])
@permission_classes([AllowAny])
def process_conversation(request):
    """
    HTTP Streaming
    """
    data = json.loads(request.body)
    conversation_id = data.get("uuid", "")
    no_save = False
    if conversation_id == "d4b92c64-0f0a-4c62-8792-9c6c9fef1d5a":
        no_save = True

    query = data.get("message", "")
    if not query or not conversation_id:
        return JsonResponse({"error": "Missing query or uuid."}, status=400)
    # 检查UUID是否存在
    if not check_uuid_valid(conversation_id):
        return JsonResponse({"error": "UUID does not exist."}, status=400)
    # 加载对话
    conversation_data = load_conversation(conversation_id)
    if conversation_data is None or conversation_data.get("status") == "COMPLETED":
        return JsonResponse({"error": "Failed to load conversation."}, status=500)
    # 判断对话是否到达上限
    if conversation_data["conversation_count"] >= 30:
        conversation_data['status'] = 'COMPLETED'
        if not no_save:
            save_conversation(conversation_id, conversation_data)
        return JsonResponse({"error": "Conversation limit reached."}, status=400)
    # 处理用户输入，更新对话内容
    conversation_data["conversation_content"].append({"role": "user", "content": query})
    conversation_data["last_activity_time"] = timezone.now().timestamp()
    conversation_data["conversation_count"] += 1
    # 保存更新后的对话
    if not no_save:
        save_conversation(conversation_id, conversation_data)
    # 模拟流式响应
    def event_stream():
        buffer = []
        yield "Retry: 1000\n\n"  # 客户端断线重连时间
        try:
            for chunk in chat_stream(conversation_data["conversation_content"]):
                yield f"data: {chunk}\n\n"
                buffer.append(chunk)
        except GeneratorExit:
            conversation_data["status"] = "COMPLETED"
            yield f"event: error\ndata: {type(e).__name__}: {e}\n\n"
        except Exception as e:
            conversation_data["status"] = "COMPLETED"
            yield f"event: error\ndata: {type(e).__name__}: {e}\n\n"
        finally:
            # 对话结束，更新状态
            conversation_data["conversation_content"].append({"role": "assistant", "content": "".join(buffer)})
            conversation_data["last_activity_time"] = timezone.now().timestamp()
            if not no_save:
                save_conversation(conversation_id, conversation_data)
    response = StreamingHttpResponse(event_stream(), content_type='text/event-stream')
    response['Cache-Control'] = 'no-cache'
    response['X-Accel-Buffering'] = 'no'
    return response

@api_view(["GET"])
@csrf_exempt
@authentication_classes([])
@permission_classes([AllowAny])
def end_conversation(request):
    # 结束对话的逻辑
    uuid = request.GET.get("uuid", "")
    no_save = False
    if uuid == "d4b92c64-0f0a-4c62-8792-9c6c9fef1d5a":
        no_save = True
    if not uuid:
        return JsonResponse({"error": "Missing uuid."}, status=400)
    # 检查UUID是否存在
    if not check_uuid_valid(uuid):
        return JsonResponse({"error": "UUID does not exist."}, status=400)
    # 加载对话
    conversation_data = load_conversation(uuid)
    if conversation_data is None:
        return JsonResponse({"error": "Failed to load conversation."}, status=500)
    # 更新状态为COMPLETED
    conversation_data["status"] = "COMPLETED"
    conversation_data["last_activity_time"] = timezone.now().timestamp()
    if not no_save:
        save_conversation(uuid, conversation_data)
        # 将数据写入数据库
        ConversationStorage().save_conversation_to_database(conversation_data)
        # 从Redis中删除
        delete_conversation(uuid)
    return JsonResponse({"code": 200, "message": "Conversation ended."})

@api_view(["POST"])
@csrf_exempt
@authentication_classes([])
@permission_classes([AllowAny])
def select_recommended_items(request):
    data = json.loads(request.body)
    selected_recommended_items = data.get("selected_recommended_items", [])
    uuid = data.get("uuid", "")
    print(selected_recommended_items, uuid)
    if not uuid:
        return JsonResponse({"error": "Missing uuid."}, status=400)
    # 检查UUID是否存在
    if not check_uuid_valid(uuid):
        return JsonResponse({"error": "UUID does not exist."}, status=400)
    # 加载对话
    conversation_data = load_conversation(uuid)
    if conversation_data is None:
        return JsonResponse({"error": "Failed to load conversation."}, status=500)
    conversation_data["selected_recommended_items"] = selected_recommended_items
    print(selected_recommended_items)
    conversation_data["last_activity_time"] = timezone.now().timestamp()
    save_conversation(uuid, conversation_data)
    # 处理用户选择推荐物品的逻辑
    return JsonResponse({"code": 200, "message": "Recommended items selected."})

@api_view(["GET"])
@csrf_exempt
@authentication_classes([])
@permission_classes([AllowAny])
def generate_report(request):
    start_str = request.query_params.get("start")
    end_str = request.query_params.get("end")
    no_report = request.query_params.get("no_report", False) == "1"

    if not start_str or not end_str:
        return HttpResponse("start/end are required ISO datetimes", status=400)

    start = parse_datetime(start_str)
    end = parse_datetime(end_str)
    if not start or not end:
        return HttpResponse("Invalid ISO datetime format", status=400)

    # 建议转为带时区的时间（如果你项目启用了 USE_TZ=True）
    if timezone.is_naive(start):
        start = timezone.make_aware(start, timezone.get_current_timezone())
    if timezone.is_naive(end):
        end = timezone.make_aware(end, timezone.get_current_timezone())

    svc = ConversationHitRateReport(
        table="lv_conversation_storage",
        json_key="selected_recommended_items",
    )
    pdf_bytes = svc.build_pdf(start, end)

    if no_report:
        return JsonResponse({
            "start": start,
            "end": end,
            "total": svc.count_total_and_hits(start, end)[0],
            "hits": svc.count_total_and_hits(start, end)[1],
            "hitrate": svc.compute_hitrate(start, end),
        })
    resp = HttpResponse(pdf_bytes, content_type="application/pdf")
    resp["Content-Disposition"] = (
        f'attachment; filename="hitrate_{start.date()}_{end.date()}.pdf"'
    )
    return resp



@api_view(["GET"])
@csrf_exempt
@authentication_classes([])
@permission_classes([AllowAny])
def health_check(request):
    no_report = request.query_params.get("no_report", "false")
    if no_report == "true":
        print("Health check OK.")
    return JsonResponse({"status": "ok"})
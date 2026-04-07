import os
from typing import Iterable, Generator
from typing import List, Dict
from django.conf import settings
from openai import OpenAI

client = OpenAI(
    api_key=getattr(settings, "OPENAI_API_KEY", os.getenv("OPENAI_API_KEY")),
    base_url=getattr(settings, "OPENAI_BASE_URL", os.getenv("OPENAI_BASE_URL")),
)

def chat_stream(messages: List[Dict], model: str = "gpt-4o-mini") -> Generator[str, None, None]:
    """
    流式返回聊天结果
    """
    completion = client.chat.completions.create(
        model=model,
        messages=messages,
        stream=True,   # 开启流式
    )
    for chunk in completion:
        if chunk.choices and chunk.choices[0].delta:  # 过滤空包
            delta = chunk.choices[0].delta
            content = getattr(delta, "content", None)
            if content:
                yield content
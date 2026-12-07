"""
这是 Pydantic 最强大的高级特性之一。场景：一个接口可能接收不同结构的数据，靠某个"标签字段"来区分
"""
from pydantic import BaseModel, Field
from typing import Literal, Union

#定义不同类型的消息

class TextMessage(BaseModel):
    type: Literal["text"]   # 标签字段
    content: str

class ImageMessage(BaseModel):
    type: Literal["image"]
    url: str
    width: int
    height: int

class AudioMessage(BaseModel):
    type: Literal["audio"]   # 标签字段
    url: str
    duration: int   # 秒


# 用 Discriminated Union 自动路由

class ChatRequest(BaseModel):
    user_id: str
    message: Union[TextMessage, ImageMessage, AudioMessage] = Field(
        discriminator="type"    # 告诉 Pydantic 用 type 字段来判断
    )


# Pydantic 根据 type 字段自动选择正确的模型 ✨
req1 = ChatRequest(
    user_id="u001",
    message={"type": "text", "content": "你好啊"}
)
print(type(req1.message))  # <class '__main__.TextMessage'>


req2 = ChatRequest(
    user_id="u001",
    message={"type": "image", "url": "https://...", "width": 800, "height": 600}
)
print(type(req2.message))  # <class '__main__.ImageMessage'

# 如果 type 不匹配任何模型 → 报错
try:
    ChatRequest(
        user_id="u001",
        message={"type": "video", "url": "https://..."}  # ❌ 没有 VideoMessage
    )
except Exception as e:
    print(e)
    # Input tag 'video' found using 'type' does not match any of the expected tags
    
#AI 场景的典型应用：Function Calling 结果分发
class SearchResult(BaseModel):
    tool: Literal["search"]
    query: str
    results: list[str]

class CalculateResult(BaseModel):
    tool: Literal["calculate"]
    expression: str
    answer: float

class WeatherResult(BaseModel):
    tool: Literal["weather"]
    city: str
    temperature: float

class ToolCallResponse(BaseModel):
    """LLM工具调用的返回结果 - 根据tool字段自动分发"""
    result: Union[SearchResult, CalculateResult, WeatherResult] = Field(
        discriminator="tool"
    )

#💡 Discriminated Union 的性能优势：普通 Union 会依次尝试每个类型直到匹配成功（O(n)）。Discriminated Union 直接根据标签字段定位到正确的类型（O(1)），在类型很多时差距明显。

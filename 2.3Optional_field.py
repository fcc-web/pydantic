from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CreatePostRequest(BaseModel):
    """创建文章的请求体 - 展示各种可选/默认写法"""

    #必填字段(没用默认值 -> 必须传)
    title: str
    content: str

    #有默认值（可选， 不传就用默认值）
    is_draft: bool = True
    category: str = "未分类"

    #Optional[T] = T | None ->可以传None
    cover_image: Optional[str] = None #可以不传（默认 None）
    subtitle: str | None = None #Python 3.10+ 写法，效果一样，但更简洁

    #Field()默认值 - 更多控制
    view_count: int = Field(default=0, ge=0) #默认值0，且必须>=0
    tags: list[str] = Field(default_factory=list) #默认值[]，且必须是list[str]类型,并且防止多个实例占同一个空列表
    """tags: list[str] = [] 这样写有隐患——所有实例会共享同一个 list 对象。Pydantic V2 已经帮你处理了这个问题（每次创建新实例），但推荐显式用 Field(default_factory=list)，代码意图更清晰"""
    #动态默认值(每次创建时计算)
    create_at: datetime = Field(default_factory=datetime.now) #每次创建时计算当前时间


#只传必填字段
post = CreatePostRequest(
    title="Hello",
    content="World"
)

print(post)
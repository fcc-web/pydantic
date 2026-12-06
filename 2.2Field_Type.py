from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, EmailStr, HttpUrl
from enum import Enum

#枚举类型
class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Article(BaseModel):
    """一篇文章 - 展示各种字段类型"""

    #基础类型
    title: str #字符串
    word_count: int #整数
    rating: float #浮点数
    is_published: bool #布尔值

    #容器类型
    tags: list[str] #字符串列表
    metadata: dict[str, str] #字符串字典
    scores: set[int] #整数集合
    coordinates: tuple[float, float] #浮点数元组

    #日期时间
    created_at: datetime #日期时间
    publish_data: date #日期

    #枚举
    priority: Priority #枚举类型

    #特殊类型（需要安装pydantic[email]）
    author_email: EmailStr #邮箱校验
    source_url: HttpUrl #URL校验

#创建实例 - pydantic会自动校验所有字段
article = Article(
    title="Pydantic V2 指南",
    word_count=5000,
    rating=4.8,
    is_published=True,
    tags=["Python", "Pydantic", "Tutorial"],
    metadata={"category": "技术", "language": "zh"},
    scores={90, 85, 90},
    coordinates=(39.9042, 116.4074),
    created_at="2024-01-15T10:30:00",
    publish_data="2024-01-20",
    priority="high",
    author_email="example@example.com",
    source_url="https://example.com"
)

#打印实例
print(article)
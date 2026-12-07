"""
model_dump() 远不止"转成字典"这么简单。它提供了丰富的参数来控制输出
"""

from pydantic import BaseModel, Field
from datetime import datetime

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    password_hash: str
    is_admin: bool = False
    created_at: datetime = Field(default_factory=datetime.now)
    internal_note: str = ""

user = UserResponse(
    id=1, name="张三", email="zhang@example.com",
    password_hash="sha256:abc123", is_admin=True,
    internal_note="VIP 客户"
)

#基础序列化
user.model_dump()
#返回完整字典（包含所有字段）

#只包含特定字段
user.model_dump(include={"id", "name", "email"})
#返回字典{"id": 1, "name": "张三", "email": "zhang@example.com"}

#排除敏感字段
user.model_dump(exclude={"password_hash", "internal_note"})
#返回字典{"id": 1, "name": "张三", "email": "zhang@example.com", "is_admin": True, "created_at": datetime.datetime(2023, 10, 1, 0, 0)}

#排除值为None的字段
user.model_dump(exclude_none=True)


#排除使用默认值的字段（只返回显式设置的）
user.model_dump(exclude_defaults=True)

#排除未显式传入的字段
user.model_dump(exclude_unset=True)
# 只返回创建时明确传入的字段（不含靠默认值填充的）


#mode="json" — 把不可 JSON 序列化的类型转成可序列化的
user.model_dump(mode="json")
# datetime 自动变成 ISO 格式字符串，而不是 datetime 对象


# ──── 直接输出 JSON 字符串 ────
user.model_dump_json(indent=2)  # 带缩进的 JSON 字符串
print(user.model_dump_json(indent=2))  # 不带缩进的 JSON 字符串


"""
参数	作用	示例
include	只输出指定字段	include={"id", "name"}
exclude	排除指定字段	exclude={"password"}
exclude_none	排除值为 None 的字段	PATCH 接口只传修改的字段
exclude_defaults	排除使用默认值的字段	减少冗余数据
exclude_unset	排除未显式传入的字段	PATCH 更新时只更新传入的字段
by_alias	用别名作为 key	返回给前端 camelCase
mode="json"	把 datetime 等转成 JSON 兼容	API 响应
"""
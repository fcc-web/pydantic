from pydantic import BaseModel, Field, computed_field
from datetime import datetime


# 基础模型：包含所有字段
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    """创建用户 — 需要密码"""
    password: str = Field(min_length=8) 

class UserResponse(UserBase):
    """API 响应 — 不暴露密码"""
    id: int
    is_active: bool = True
    created_at: datetime

    @computed_field # V2 新特性：计算字段 ✨
    @property
    def display_name(self) -> str:
        """自动计算的展示名（序列化时自动包含）"""
        return f"{self.name}({self.email.split('@')[0]})"

class UserAdmin(UserResponse):
    """管理员视图 — 额外信息"""
    last_login_ip: str | None = None
    internal_note: str = ""

# FastAPI 中的典型用法
from fastapi import FastAPI

app = FastAPI()

@app.post("/users", response_model=UserResponse)
async def create_user(data: UserCreate):
    # data 包含 password（用于创建）
    # 但返回 UserResponse（不含 password）
    user = save_to_db(data)
    return UserResponse(
        id=user.id,
        name=data.name,
        email=data.email,
        created_at=datetime.now(),
    )

# UserResponse 序列化结果：
# {
#   "id": 1,
#   "name": "张三",
#   "email": "zhang@example.com",
#   "is_active": true,
#   "created_at": "2024-01-15T10:30:00",
#   "display_name": "张三（zhang）"     ← computed_field 自动计算
# }
# 注意：没有 password！



"""
computed_field 的价值：

序列化时自动包含计算结果，不需要在数据库里存
类型安全——有 -> str 返回类型标注
自动出现在 JSON Schema / Swagger 文档中
💡 设计模式：UserBase（共享字段）→ UserCreate（输入模型，含密码）→ UserResponse（输出模型，不含密码）→ UserAdmin（管理员扩展）。这是 FastAPI 官方推荐的模型分层模式。
"""


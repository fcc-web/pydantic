"""
泛型模型解决的问题是：多个模型结构相同，只是内部数据类型不同。最经典的场景就是统一 API 响应格式。
"""

from pydantic import BaseModel
from typing import Generic, TypeVar, Optional

# 定义泛型变量
T = TypeVar("T") #声明一个 “可变类型标签

class ApiResponse(BaseModel, Generic[T]):
    """统一 API 响应格式 — 泛型版"""

    code: int = 200
    message: str = 'success'
    data: Optional[T] = None

# 定义具体的数据模型
class User(BaseModel):
    id: int
    name: str

class Article(BaseModel):
    id: int
    title: str
    content: str

# 使用泛型 — 不同接口返回不同的 data 类型

# 1.返回单个用户
response_user = ApiResponse[User](
    data=User(id=1, name='张三')
)
print(response_user)
# {"code": 200, "message": "success", "data": {"id": 1, "name": "张三"}}

# 2.返回文章列表
response_articles = ApiResponse[list[Article]](
    data=[
        Article(id=1, title="Pydantic 教程", content="..."),
        Article(id=2, title="FastAPI 实战", content="..."),
    ]
)
print(response_articles)

# 返回错误（data 为 None）
response_error = ApiResponse[None](
    code=404,
    message="用户不存在",
)
print(response_error)

#在 FastAPI 中使用泛型响应：
from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}", response_model=ApiResponse[User])
async def get_user(user_id: int):
    user = await find_user(user_id)
    if not user:
        return ApiResponse(code=404, message="用户不存在")
    return ApiResponse(data=user)

@app.get("/articles", response_model=ApiResponse[list[Article]])
async def list_articles():
    articles = await get_all_articles()
    return ApiResponse(data=articles)

# 泛型的价值：一套 ApiResponse 模型，搭配不同的类型参数，就能适配所有接口的响应格式。Swagger 文档也会自动生成正确的 Schema。



"""
别名系统解决的问题是：外部数据的字段名和 Python 代码中的变量名不一致。
最典型的场景：前端传 camelCase（userName），Python 用 snake_case（user_name）
"""

from pydantic import BaseModel, Field, ConfigDict


# 方式 1：alias — 同时用于输入和输出
class UserV1(BaseModel):
    user_name: str = Field(alias="userName")
    email_address: str = Field(alias="emailAddress")

# 用别名创建(模拟前端传来的 JSON)
user = UserV1(userName="张三", emailAddress="zhang@example.com")
print(user.user_name)           # "张三"（用 Python 属性名访问）
print(user.model_dump())         # {'user_name': '张三', ...}（默认用 Python 名）
print(user.model_dump(by_alias=True))  # {'userName': '张三', ...}（用别名输出）

# 方式 2：分别控制输入别名和输出别名（V2 新特性）
class UserV2(BaseModel):
    user_name: str = Field(
        validation_alias="userName",       # 输入时用 camelCase
        serialization_alias="user_name",   # 输出时用 snake_case
    )

# 前端传 camelCase，后端存 snake_case
user = UserV2(userName="李四")
print(user.model_dump(by_alias=True))  # {'user_name': '李四'}

#方式 3:全局自动转换(最推荐 ✨)
from pydantic import AliasGenerator
from pydantic.alias_generators import to_camel

class UserV3(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,       # 自动把 snake_case 转 camelCase
        populate_by_name=True,          # 允许同时用 Python 名和别名
    )

    user_name: str
    email_address: str
    phone_number: str | None = None


# 两种方式都能创建
user_a = UserV3(userName="张三", emailAddress="a@b.com")      # camelCase ✅
user_b = UserV3(user_name="张三", email_address="a@b.com")    # snake_case ✅

print(user_a.model_dump(by_alias=True))
# {'userName': '张三', 'emailAddress': 'a@b.com', 'phoneNumber': None}
print(user_b.model_dump(by_alias=True))
# {'userName': '张三', 'emailAddress': 'a@b.com', 'phoneNumber': None}


"""
💡 生产推荐：用 alias_generator=to_camel + populate_by_name=True。一行配置搞定全部字段的命名风格转换，不用给每个字段手动写 alias。
"""
"""
field_validator 用于校验单个字段的值。它在 Pydantic 完成类型转换之后执行（默认是 after 模式）
field_validator(mode="after")的 `after`，意思是**这个字段自己完成类型转换**，不等于「整个模型实例已经构造完成」
"""

from pydantic import BaseModel, field_validator
import re #正则表达式

class CreateUserRequest(BaseModel):
    username: str
    age: int
    phone: str
    password: str

    @field_validator("username")#标记这个函数是 `username` 这个字段的校验函数
    @classmethod
    def username_must_be_valid(cls, v: str) -> str:
        """用户名校验: 2-20位, 只能包含字母数字下划线"""
        if len(v) < 2 or len(v) > 20:
            raise ValueError("用户名长度必须在2-20位之间")
        if not re.match(r'^[a-zA-Z0-9_\u4e00-\u9fa5]+$', v):#`\u4e00-\u9fa5`：所有中文字符
            raise ValueError("用户名只能包含字母、数字、下划线、中文")
        return v

    @field_validator("age")
    @classmethod
    def age_must_be_valid(cls, v:int) -> int:
        """年龄校验: 0-150"""
        if v < 0 or v > 150:
            raise ValueError("年龄必须在0-150之间")
        return v

    @field_validator("phone")
    @classmethod
    def phone_must_be_valid(cls, v: str) -> str:
        """手机号校验: 11位数字"""
        v = v.replace("-", "").replace(" ", "")
        if not re.match(r'^1[3-9]\d{9}$', v):
            raise ValueError("手机号格式不正确")
        return v

    @field_validator("password")
    @classmethod
    def password_must_be_valid(cls, v: str) -> str:
        """密码强度校验"""
        if len(v) < 8:
            raise ValueError("密码长度必须大于等于8位")
        if not re.search(r'[A-Z]', v):
            raise ValueError("密码必须包含大写字母")
        if not re.search(r'[0-9]', v):
            raise ValueError("密码必须包含数字")
        return v


#合法数据
user = CreateUserRequest(
    username="张三",
    age=18,
    phone="138-1234-5678",
    password="MyPass123",
)
print(user.phone) #13812345678

#非法数据
try:
    CreateUserRequest(
        username="a",           # 太短
        age=-1,                 # 负数
        phone="123",            # 格式错
        password="weak",        # 太弱
    )
except ValueError as e:
    print(e)



#一个validator函数可以同时校验多个字段
class Product(BaseModel):
    name: str
    description: str
    category: str

    @field_validator("name", "description", "category")
    @classmethod
    def no_empty_strings(cls, v: str) -> str:
        """所有字符串字段都不允许为空"""
        if not v.strip():
            raise ValueError("字符串不能为空")
        return v.strip()




"""field_validator 的返回值会作为字段的最终值。所以你可以在校验器里做数据清洗（去空格、格式化手机号等），一举两得"""

"""
#Pydantic v2 支持,老写法，必须 @classmethod + cls,下面写法不需要@classmethod + cls
@field_validator("username")
def check_name(v: str):
    v = v.strip()
    if len(v) < 2:
        raise ValueError("用户名长度不能小于2")
    return v
"""
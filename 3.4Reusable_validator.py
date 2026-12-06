"""
field_validator 的一个缺点是：校验逻辑绑定在特定模型上，无法跨模型复用。如果 10 个模型都有 phone 字段，你需要写 10 次一模一样的校验器。

Pydantic V2 引入了 Annotated + AfterValidator 来解决这个问题——把校验逻辑定义为可复用的类型
"""

from typing import Annotated
from pydantic import AfterValidator, BaseModel
import re

#定义可复用的校验函数
def validate_phone(v: str) -> str:
    """手机号校验 + 格式清洗"""
    v = v.replace("-", "").replace(" ", "")
    if not re.match(r"1[3-9]\d{9}$", v):
        raise ValueError("手机号格式错误")
    return v

def validate_non_empty(v: str) -> str:
    """非空字符串校验"""
    if not v:
        raise ValueError("不能为空白字符串")
    return v

def validate_positive(v: int) -> int:
    """正整数校验"""
    if v <= 0:
        raise ValueError("必须为正整数")
    return v


#用Annotated创建可复用的类型别名

PhoneNumber = Annotated[str, AfterValidator(validate_phone)]
NonEmptyStr = Annotated[str, AfterValidator(validate_non_empty)]
PositiveInt = Annotated[int, AfterValidator(validate_positive)]


# 在任何模型中直接使用 — 零重复代码

class UserModel(BaseModel):
    name: NonEmptyStr
    phone: PhoneNumber
    age: PositiveInt

class OrderModel(BaseModel):
    customer_name: NonEmptyStr
    customer_phone: PhoneNumber    # 复用同一个校验逻辑 ✨
    quantity: PositiveInt

class EmployeeModel(BaseModel):
    full_name: NonEmptyStr
    mobile: PhoneNumber            # 又复用了 ✨
    department_id: PositiveInt
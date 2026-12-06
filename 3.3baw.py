"""
前面的例子都用了默认的 after 模式。Pydantic V2 实际提供了 3 种校验时机
数据传入 → [before 校验] → Pydantic 类型转换 → [after 校验] → 最终值
                                ↑
                          [wrap 校验] 包裹整个过程
"""

#同一个场景对比三种模式


from pydantic import BaseModel, field_validator

#after模式(默认):类型转换之后执行

class UserAfter(BaseModel):
    age: int

    @field_validator("age", mode='after')
    @classmethod
    def check_age(cls, v:int) -> int:
        if v < 0:
            raise ValueError("age must be positive")
        return v

user_after = UserAfter(age="24")


#before模式:类型转换之前执行

class UserBefore(BaseModel):
    age: int

    @field_validator("age", mode='before')
    def preprocess_age(v: int) -> int:
        #v还是原始输入，可能是任何类型
        if isinstance(v, str) and v.endswith("岁"):
            v = v.replace("岁", "") #去掉岁字
        return v #返回后 Pydantic 再做类型转换

print(UserBefore(age="25岁").age) # ✅ "25岁" → "25" → 25


#wrap 模式：包裹整个校验过程（最灵活）
from pydantic.functional_validators import WrapValidator

class UserWrap(BaseModel):
    age: int

    @field_validator("age", mode='wrap')
    def wrap_age(v , handler):
        # handler = Pydantic 的默认校验逻辑
        # 你可以在调用 handler 前后做任何事
        print(f"原始值: {v}")
        print(f"类型转换前: {type(v)}")
        result = handler(v)  # 调用默认校验（类型转换 + 约束检查）
        print(f"转换后: {result}")
        print(f"类型转换后: {type(result)}")
        return result

print(UserWrap(age="25").age)


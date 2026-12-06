"""
field_validator 只能看到自己负责的那个字段。如果校验逻辑需要同时看多个字段（比如"结束日期必须晚于开始日期"），就需要 model_validator
@model_validator(mode="after")：全部字段处理完、实例造好了，是实例方法，用 `self`，不需要 `@classmethod`
"""


from pydantic import BaseModel, model_validator
from datetime import date

class EventRequest(BaseModel):
    """活动创建请求 - 需要跨字段校验"""
    name: str
    start_date: date
    end_date: date
    min_participants: int
    max_participants: int

    @model_validator(mode='after')
    def check_dates_and_participants(self):
        """校验日期和人数的逻辑关系"""

        #1. 结束日期必须晚于开始日期
        if self.end_date <= self.start_date:
            raise ValueError("结束日期必须晚于开始日期")

        #2. 最大人数必须 >= 最小人数
        if self.max_participants < self.min_participants:
            raise ValueError(
                f"最大人数({self.max_participants})不能小于"
                f"最小人数({self.min_participants})"
            )
        return self


# ❌ 日期不合逻辑
try:
    EventRequest(
        name="年会",
        start_date="2024-12-31",
        end_date="2024-12-01",     # 结束比开始早！
        min_participants=10,
        max_participants=5,         # 最大 < 最小！
    )
except Exception as e:
    print(e)
    # 1 validation error for EventRequest
    # 结束日期必须晚于开始日期


#另一个场景：密码确认
class RegisterForm(BaseModel):
    email: str
    password: str
    password_confirm: str

    @model_validator(mode='after')
    def passwords_match(self):
        if self.password != self.password_confirm:
            raise ValueError("密码和确认密码不一致")
        return self

"""💡 field_validator vs model_validator 选型：校验只涉及一个字段 → field_validator；校验涉及多个字段的关系 → model_validator"""
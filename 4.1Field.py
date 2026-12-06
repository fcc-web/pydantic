"""
前面用 Field() 只设了 min_length、ge 这些简单约束。实际上 Field() 能做的事远不止这些——它是 Pydantic 中控制字段行为最精细的工具
"""


from pydantic import BaseModel, Field
from datetime import datetime

class Product(BaseModel):
    """商品模型 - 展示Field()的各种参数"""


    #约束类参数
    name: str = Field(
        min_length=1, # 最小长度
        max_length=100,  # 最大长度
    )

    price: float = Field(
        gt=0, #大于0(不包含0)
        le=999999.99, #小于等于
        # ge=0  → 大于等于
        # lt=100 → 小于
    )

    stock: int = Field(
        ge=0,                   # 大于等于 0
        default=0,              # 默认值
    )

    tags: list[str] = Field(
        min_length=1,           # 列表至少 1 个元素
        max_length=10,          # 列表最多 10 个元素
        default_factory=list,
    )

    #文档类参数
    description: str = Field(
        default="",
        title="商品描述",
        description="商品的详细描述",
        examples=["Iphone 16 Pro Max"],
    )


    #特殊行为参数
    sku: str = Field(
        pattern=r'^[A-Z]{2}-\d{6}$',       # 正则约束（如 "AB-123456"）
    )
    created_at: datetime = Field(
        default_factory=datetime.now,
        exclude=True,                       # 序列化时排除此字段
    )
    internal_code: str = Field(
        default="",
        repr=False,                         # print 时不显示此字段
    )


# 创建实例
product = Product(
    name="MacBook Pro",
    price=14999.00,
    sku="MB-000001",
    tags=["电脑", "苹果"],
)

print(product)
# name='MacBook Pro' price=14999.0 stock=0 tags=['电脑', '苹果'] ...
# 注意 internal_code 不会显示（repr=False）

print(product.model_dump())
# 注意 created_at 不会出现（exclude=True）

"""
Field() 参数速查表：

参数	适用类型	作用
default / default_factory	所有	默认值 / 可变类型默认值工厂
gt / ge / lt / le	数值	大于/大于等于/小于/小于等于
min_length / max_length	str / list	最小/最大长度
pattern	str	正则表达式约束
title / description	所有	Swagger 文档标题/描述
examples	所有	文档示例值
exclude	所有	model_dump() 时排除
repr	所有	print() 时是否显示
alias	所有	字段别名（下节详讲）
frozen	所有	字段不可修改

💡 和 field_validator 的分工：Field() 处理"声明式约束"（长度、范围、正则），field_validator 处理"逻辑性校验"（业务规则、跨字段关系）。能用 Field() 搞定的就不要写 validator。
"""
"""
真实项目中，数据结构往往是多层嵌套的。Pydantic 天然支持模型嵌套——外层模型会自动校验内层模型的所有字段
"""

from pydantic import BaseModel, Field
from datetime import datetime

#定义子模型
class Address(BaseModel):
    city: str
    district: str
    street: str
    zip_code: str | None = None

class Education(BaseModel):
    school: str
    degree: str # "本科" | "硕士" | "博士"
    year: int = Field(ge=1950, le=2030)

#父模型中引用子模型
class UserProfile(BaseModel):
    name: str
    age: int
    address: Address #嵌套单个子模型
    education: list[Education] #嵌套子模型列表
    emergency_contact: Address | None = None #可选的嵌套子模型

#创建实例 - 可以传字典，pydantic自动转换为嵌套模型
profile = UserProfile(
    name="张三",
    age=28,
    address={
        "city": "北京",
        "district": "海淀区",
        "street": "中关村大街",
    },
    education=[
        {"school": "北京大学", "degree": "本科", "year": 2018},
        {"school": "清华大学", "degree": "硕士", "year": 2021},
    ],
)


#访问嵌套字段
print(profile.address.city) #北京
print(profile.education[0].school) #北京大学
print(type(profile.address)) #<class 'pydantic.main.Address'>


#序列化 - 嵌套模型也会递归转换
print(profile.model_dump())
print(type(profile.model_dump())) #<class 'dict'>
print(type(profile)) #<class 'pydantic.main.UserProfile'>



#嵌套校验的威力：如果内层数据不合法，Pydantic 会精确定位到出错的字段路径：
try:
    UserProfile(
        name="李四",
        age=25,
        address={"city": "上海", "district": "浦东"},  # ❌ 缺少 street
        education=[
            {"school": "复旦", "degree": "本科", "year": 1900},  # ❌ year < 1950
        ],
    )
except Exception as e:
    print(e)
    # 2 validation errors for UserProfile
    # address.street
    #   Field required
    # education.0.year
    #   Input should be greater than or equal to 1950
from typing import Annotated
from pydantic import BaseModel, BeforeValidator, AfterValidator, Field
import re

#自定义类型1：中国身份证号
def validate_id_card(v: str) -> str:
    """校验18位身份证号"""
    v = v.strip().upper() #X转大写
    if not re.match(r'^\d{17}[\dX]$', v):
        raise ValueError("身份证必须是18位数字或17位数字+X")
    return v

IDCard = Annotated[str, AfterValidator(validate_id_card)]

# 自定义类型 2：JSON 字符串 → 自动解析为 dict
import json

def parse_json_string(v):
    """如果传入 JSON 字符串，自动解析为 dict"""
    if isinstance(v, str):
        try:
            return json.loads(v)
        except json.JSONDecodeError:
            raise ValueError("无效的 JSON 字符串")
    return v

JsonDict = Annotated[dict, BeforeValidator(parse_json_string)]


# 自定义类型 3：非空去重列表
def deduplicate_and_clean(v: list[str]) -> list[str]:
    """去重 + 去空字符串 + 保持顺序"""
    seen = set()
    result = []
    for item in v:
        item = item.strip()
        if item and item not in seen:
            seen.add(item)
            result.append(item)
    return result

UniqueStrList = Annotated[list[str], AfterValidator(deduplicate_and_clean)]

# 在模型中使用自定义类型
class UserProfile(BaseModel):
    name: str
    id_card: IDCard                     # 身份证号校验
    preferences: JsonDict               # JSON 字符串自动解析
    skills: UniqueStrList               # 自动去重

profile = UserProfile(
    name="张三",
    id_card="11010519900101001X",
    preferences='{"theme": "dark", "lang": "zh"}',  # 传 JSON 字符串 ✨
    skills=["Python", "Python", " ", "FastAPI", "Python"],  # 自动去重 ✨
)

print(profile.preferences)  # {'theme': 'dark', 'lang': 'zh'}（已解析为 dict）
print(type(profile.preferences) is dict)  # True
print(profile.skills)        # ['Python', 'FastAPI']（已去重去空）

#💡 实用建议：大多数场景用 Annotated + BeforeValidator/AfterValidator 组合就够了，不需要去实现底层的 __get_pydantic_core_schema__。后者是给框架作者/库作者用的。
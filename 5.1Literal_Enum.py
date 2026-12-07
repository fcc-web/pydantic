#限定取值范围两种方式

from pydantic import BaseModel
from typing import Literal
from enum import Enum


# 方式 1：Literal — 轻量级，适合简单场景

class LLMRequest(BaseModel):
    model: Literal["gpt-4o", "gpt-4o-mini", "deepseek-chat"]
    temperature: float = 0.7

LLMRequest(model="gpt-4o")          # ✅
#LLMRequest(model="claude-3")        # ❌ 不在允许列表中


# 方式 2：Enum — 更正式，适合复杂场景

class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

class Task(BaseModel):
    name: str
    status: TaskStatus = TaskStatus.PENDING

task = Task(name="数据清洗", status="running")  # 字符串自动转枚举 ✨
print(task.status)         # TaskStatus.RUNNING
print(task.status.value)   # "running"

# 序列化时自动转回字符串
print(task.model_dump_json())
print(type(task.model_dump(mode="json")["status"]))  # str
# {'name': '数据清洗', 'status': 'running'}

"""
Literal vs Enum 选型：

维度	     Literal	              Enum
代码量	     极少（一行）	       较多（定义类）
可复用性	❌ 内联定义	     ✅ 独立类，多处引用
IDE 支持	   一般	                好（自动补全）
扩展能力	  只有值	          可以加方法/属性
推荐场景	2-5 个固定值	      正式的状态/类型定义
💡 经验法则：随手写的限定用 Literal，作为项目核心概念的状态/类型用 Enum
"""


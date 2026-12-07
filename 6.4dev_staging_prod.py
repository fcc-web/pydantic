"""
真实项目需要在不同环境加载不同配置。推荐方案：一套代码 + 多个 .env 文件 + 环境变量切换。
"""


"""
项目根目录/
├── .env                 # 默认配置（开发环境）
├── .env.staging         # 预发布环境
├── .env.production      # 生产环境
├── .env.example         # 模板（提交到 Git）
└── config.py            # 配置加载逻辑
"""

# config.py

import os
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_nested_delimiter="__",
    )

    # 环境标识
    environment: str = "development"   # development / staging / production
    debug: bool = False

    # ... 其他配置字段 ...
    database_url: str = "sqlite:///./dev.db"
    api_key: str = ""


@lru_cache() #缓存，**这个函数只会执行一次**`lru_cache` 缓存的是函数返回值，所以全应用拿到的是同一个 `settings`。
def get_settings() -> Settings:
    """
    单例模式获取配置（全应用只加载一次）
    
    通过 APP_ENV 环境变量切换配置文件：
    - APP_ENV=staging  → 加载 .env.staging
    - APP_ENV=production → 加载 .env.production
    - 默认 → 加载 .env
    """
    env = os.getenv("APP_ENV", "development")
    env_file = f".env.{env}" if env != "development" else ".env"
    
    return Settings(_env_file=env_file) #`_env_file` 是构造时的参数，优先级高于 `model_config` 里写的 `env_file`，所以实现动态切换文件,构造函数 > 环境变量 > .env > 默认值

# 使用方式
settings = get_settings()

#在 FastAPI 中用依赖注入获取配置：
from fastapi import FastAPI, Depends

app = FastAPI()

@app.get("/health")
async def health_check(settings: Settings = Depends(get_settings)):
    return {
        "status": "ok",
        "environment": settings.environment,
        "debug": settings.debug,
    }

"""
部署命令示例：
# 开发环境（默认）
uvicorn main:app --reload

# 预发布环境
APP_ENV=staging uvicorn main:app

# 生产环境
APP_ENV=production uvicorn main:app --workers 4
"""

#💡 @lru_cache 的作用：确保 get_settings() 只执行一次，后续调用直接返回缓存的实例。避免每次请求都重新读取 .env 文件。
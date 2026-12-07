"""
Nested Configuration and Grouping
"""


from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict

#子配置# 子配置（普通 BaseModel，不是 BaseSettings）

class DatabaseConfig(BaseModel):
    url: str = "sqlite:///./dev.db"
    pool_size: int = 5
    echo: bool = False

class RedisConfig(BaseModel):
    host: str = "localhost"
    port: int = 6379
    db: int = 0

class LLMConfig(BaseModel):
    api_key: str = ""
    model: str = "deepseek-chat"
    temperature: float = 0.7
    max_tokens: int = 2000

# 主配置
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env_example_2",
        env_nested_delimiter="__",     # 用双下划线分隔嵌套层级 ✨
    )

    app_name: str = "MyApp"
    debug: bool = False


    database: DatabaseConfig = DatabaseConfig()
    redis: RedisConfig = RedisConfig()
    llm: LLMConfig = LLMConfig()

settings = Settings()
print(settings.database.url)       # "postgresql://user:pass@db:5432/mydb"
print(settings.llm.api_key)        # "sk-proj-abc123"
print(settings.redis.host)         # "redis-server"


"""
env_nested_delimiter="__" 是关键配置——它告诉 Pydantic 用双下划线 __ 来解析嵌套层级。DATABASE__URL → settings.database.url。
"""


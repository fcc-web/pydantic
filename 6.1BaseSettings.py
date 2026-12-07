#BaseSettings 基础用法


from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    """应用配置 — 自动从环境变量读取"""


    # 数据库配置
    datebase_url: str = "sqlite:///.dev.db"
    db_pool_size: int = 5

    # API 配置
    api_key: str                       # 必填！没有默认值 → 必须设置环境变量
    api_base_url: str = "https://api.openai.com/v1"

    # 应用配置
    debug: bool = False
    port: int = 8000
    allowed_origins: list[str] = ["heep://localhost:3000"]

# 方式 1：从环境变量读取
"""
在终端中设置：Linux / Mac 终端：export API_KEY=sk-xxx

Windows PowerShell：$env:API_KEY="sk-xxx"

Windows CMD：set API_KEY=sk-xxx
"""
settings = Settings()
print(settings.api_key) # "sk-xxx"（从环境变量读取）

# 方式 2：直接传参（用于测试）
settings = Settings(api_key="sk-test-key", debug=True)
print(settings.api_key)

"""
关键行为：

BaseSettings 会自动从环境变量读取与字段同名的值（不区分大小写）
字段名 database_url → 环境变量 DATABASE_URL
有默认值的字段可以不设环境变量；没有默认值的必须设置，否则启动报错
💡 和 os.getenv() 的区别：os.getenv("PORT") 返回字符串，你需要手动 int() 转换。BaseSettings 自动做类型转换 + 校验——PORT=abc 会直接报错，而不是到运行时才崩。
"""